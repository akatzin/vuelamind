#!/usr/bin/env python3
"""Sube el vault a un repositorio de GitHub de la persona, lo comprueba y lo restaura.

GitHub es una copia de un solo sentido: `subir` empuja y nada baja solo al vault. El vault no se
vuelve repositorio: el árbol se arma en una carpeta temporal, fuera de él, sobre la punta remota,
y se empuja sin forzar. Cada subida es un commit y la historia no se reescribe.

    python3 respaldo_git.py subir <vault> <cuenta>/<repo> [--a-la-vista [--primera]
                            [--respaldo <cuenta>/<repo>] [--no-sale <archivo>]]
                            [--autor <nombre>] [--instancia <nombre>] [--json]
    python3 respaldo_git.py comprobar <vault> <cuenta>/<repo> [--a-la-vista] [--json]
    python3 respaldo_git.py restaurar <cuenta>/<repo> <carpeta-vacía> [--json]

Los dos modos:

  respaldo     el repositorio es privado y solo lo lee su dueño; si no, no sube. Sube el vault
               menos lo que nunca sale.
  a-la-vista   otro repositorio, distinto del respaldo (`--respaldo` lo comprueba). Sube el vault
               menos lo que nunca sale y lo marcado: una nota con `a-la-vista: no` en su
               frontmatter, o una carpeta con un archivo `.no-a-la-vista`. Antes de subir corre el
               barrido de `barrido_plantilla.py` (llaves, correos, teléfonos y los términos de
               `--no-sale`, uno por renglón); con un hallazgo, no sube nada. La primera subida a un
               repositorio vacío pide `--primera`, que va solo con el sí de la persona.

Lo que nunca sale: `.git/`, `.cierre.lock/`, `__pycache__/`, `.DS_Store`, los enlaces simbólicos, los
archivos de más de 50 MB, los que por su nombre son credenciales (`.env`, `*.pem`, `*.key`, `*.p12`,
`*.pfx`, `*.token`, `*secret*`, `id_rsa*`, `id_ed25519*`, `id_ecdsa*`) y los que tienen dentro algo que
parece una llave. Cada omitido se nombra en la salida, con su razón.

`subir` corre `comprobar` cuando la última comprobación de esa máquina tiene más de 7 días.
`comprobar` trae la punta remota a una carpeta temporal y compara cada archivo con el vault.
`restaurar` trae la punta a una carpeta vacía y nunca escribe sobre una con contenido.

La llave es un token del dueño solo para ese repositorio (Contents: write, Metadata: read). Se
busca en este orden: la variable VUELAMIND_GIT_TOKEN, el llavero (servicio `vuelamind-git`, cuenta
`<cuenta>/<repo>`) y `~/.config/vuelamind-git/<cuenta>__<repo>.token`, con permisos 600. Llega a git
por un ayudante de credenciales que solo nombra la variable: nunca va en la línea de órdenes ni en
la salida.

Salidas: 0 = subido, al día, igual o restaurado · 1 = `comprobar` encontró diferencias ·
2 = error de uso · 3 = no se hizo (el motivo, en la salida)
"""
import datetime
import fnmatch
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import barrido_plantilla  # noqa: E402

VERSION = "1"
REPO = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9._-]{1,100}$")
URL_GIT = "https://github.com/{}.git"
API_GITHUB = "https://api.github.com"
ENV_LLAVE = "VUELAMIND_GIT_TOKEN"
SERVICIO = "vuelamind-git"
ESPERA = 120
DIAS_COMPROBAR = 7
TOPE_BYTES = 50 * 1024 * 1024
AYUDANTE = ('!f(){ test "$1" = get || return 0; echo username=x-access-token; '
            f'echo "password=${ENV_LLAVE}"; }}; f')
CORREO_AUTOR = "cierre@vuelamind.invalid"

CARPETAS_FUERA = {".git", ".cierre.lock", "__pycache__"}
ARCHIVOS_FUERA = {".DS_Store"}
CREDENCIALES = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "*.token", "*secret*",
                "id_rsa*", "id_ed25519*", "id_ecdsa*"]
MARCA_CARPETA = ".no-a-la-vista"
MARCA_NOTA = re.compile(r"^a-la-vista:\s*(no|false)\s*$", re.I | re.M)


def carpeta_estado():
    return pathlib.Path.home() / ".config" / "vuelamind-git"


def ruta_llave(repo):
    return carpeta_estado() / (repo.replace("/", "__") + ".token")


def ruta_comprobado(repo):
    return carpeta_estado() / (repo.replace("/", "__") + ".comprobado")


# --- qué sube -------------------------------------------------------------------------------

def frontmatter(texto):
    if not texto.startswith("---"):
        return ""
    fin = texto.find("\n---", 3)
    return texto[3:fin] if fin > 0 else ""


def seleccion(vault, a_la_vista):
    """([(ruta relativa, ruta)], [(ruta relativa, razón)]): lo que sube y lo que no."""
    suben, omitidos = [], []
    marcadas = set()
    if a_la_vista:
        marcadas = {m.parent for m in vault.rglob(MARCA_CARPETA) if m.is_file()}
    for ruta in sorted(vault.rglob("*")):
        rel = ruta.relative_to(vault)
        partes = set(rel.parts)
        if partes & CARPETAS_FUERA or ruta.name in ARCHIVOS_FUERA:
            continue
        if ruta.is_symlink():
            omitidos.append((rel.as_posix(), "enlace simbólico"))
            continue
        if not ruta.is_file():
            continue
        if "\n" in rel.as_posix() or "\t" in rel.as_posix():
            omitidos.append((rel.as_posix().replace("\n", "\\n"), "nombre con salto de línea o tabulador"))
            continue
        if any(fnmatch.fnmatch(ruta.name.lower(), p) for p in CREDENCIALES):
            omitidos.append((rel.as_posix(), "credencial por su nombre"))
            continue
        if ruta.stat().st_size > TOPE_BYTES:
            omitidos.append((rel.as_posix(), "más de 50 MB"))
            continue
        if a_la_vista:
            if ruta.name == MARCA_CARPETA or any(m == ruta.parent or m in ruta.parents for m in marcadas):
                continue
            if ruta.suffix == ".md" and MARCA_NOTA.search(frontmatter(barrido_plantilla.leer(ruta))):
                continue
        suben.append((rel.as_posix(), ruta))
    return suben, omitidos


def llaves_dentro(archivos):
    """Lo que parece una llave: [(ruta relativa, renglón, clase)]."""
    hallados = []
    for rel, ruta in archivos:
        for n, linea in enumerate(barrido_plantilla.leer(ruta).splitlines(), 1):
            for clase, patron in barrido_plantilla.LLAVES:
                if patron.search(linea):
                    hallados.append((rel, n, clase))
                    break
    return hallados


def terminos_no_sale(ruta):
    buscados = {}
    if ruta:
        for linea in pathlib.Path(ruta).read_text(encoding="utf-8").splitlines():
            t = barrido_plantilla.nfc(linea.strip())
            if t:
                buscados[t.lower()] = "correo" if "@" in t else "nombre"
    return buscados


# --- GitHub ---------------------------------------------------------------------------------

def buscar_llave(repo):
    """(llave, problema). La llave no se imprime nunca."""
    valor = os.environ.get(ENV_LLAVE, "").strip()
    if valor:
        return valor, None
    security = shutil.which("security")
    if security:
        try:
            r = subprocess.run([security, "find-generic-password", "-s", SERVICIO, "-a", repo, "-w"],
                               capture_output=True, text=True, timeout=ESPERA)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip(), None
        except (OSError, subprocess.SubprocessError):
            pass
    ruta = ruta_llave(repo)
    if ruta.is_file():
        if ruta.stat().st_mode & 0o077:
            return None, (f"{ruta} lo pueden leer otros: `chmod 600` antes de usarlo, y si estuvo "
                          "abierto, que el dueño revoque la llave y pida otra")
        valor = ruta.read_text(encoding="utf-8").strip()
        if valor:
            return valor, None
    return None, (f"no hay llave para {repo}. La guarda el dueño, en su terminal:\n"
                  f"    security add-generic-password -U -s {SERVICIO} -a {repo} -w\n"
                  f"o en {ruta} con permisos 600. Donde el entorno la pone, va en {ENV_LLAVE}.")


def api_github(ruta, llave):
    """(código HTTP, JSON) de un GET; (0, None) si no se alcanzó."""
    pedido = urllib.request.Request(API_GITHUB + ruta, headers={
        "Authorization": f"Bearer {llave}", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "vuelamind-respaldo-git"})
    try:
        with urllib.request.urlopen(pedido, timeout=ESPERA) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, None
    except (OSError, ValueError):
        return 0, None


def repo_de(repo, llave):
    """(datos del repo, problema)."""
    codigo, datos = api_github(f"/repos/{repo}", llave)
    if codigo in (401, 403):
        return None, f"GitHub no acepta la llave para {repo} ({codigo}): que el dueño la revise"
    if codigo == 404:
        return None, f"GitHub no encuentra {repo}, o la llave no lo alcanza (404)"
    if codigo != 200 or not isinstance(datos, dict):
        return None, f"no se alcanzó la API de GitHub ({codigo or 'sin respuesta'})"
    return datos, None


def repo_cerrado(repo, llave):
    """None si el repo es privado y nadie más que su dueño lo lee; si no, por qué no se sube."""
    datos, problema = repo_de(repo, llave)
    if problema:
        return problema
    if datos.get("private") is not True:
        return f"{repo} no es privado: no se sube, y el dueño lo vuelve privado antes del próximo cierre"
    duenio = (datos.get("owner") or {}).get("login", "")
    codigo, gente = api_github(f"/repos/{repo}/collaborators?affiliation=all&per_page=100", llave)
    if codigo != 200 or not isinstance(gente, list):
        return (f"no se pudo ver quién más lee {repo} ({codigo or 'sin respuesta'}): la llave "
                "necesita leer los metadatos del repo")
    otros = sorted({g.get("login", "") for g in gente} - {duenio})
    if otros:
        return f"{repo} lo leen {len(otros)} cuenta(s) además de su dueño: el respaldo no se sube"
    return None


# --- git ------------------------------------------------------------------------------------

class Git:
    """Un repositorio desnudo temporal, fuera del vault, con la llave en el entorno."""

    def __init__(self, repo, llave, autor="vuelamind", momento=None):
        self.repo = repo
        self.url = URL_GIT.format(repo)
        self.tmp = tempfile.mkdtemp(prefix="vuelamind-git-")
        momento = (momento or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.entorno = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.entorno.update({
            "GIT_DIR": os.path.join(self.tmp, "repo.git"),
            "GIT_INDEX_FILE": os.path.join(self.tmp, "index"),
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0",
            "GIT_ASKPASS": "", "SSH_ASKPASS": "", ENV_LLAVE: llave,
            "GIT_AUTHOR_NAME": autor, "GIT_AUTHOR_EMAIL": CORREO_AUTOR,
            "GIT_COMMITTER_NAME": autor, "GIT_COMMITTER_EMAIL": CORREO_AUTOR,
            "GIT_AUTHOR_DATE": momento, "GIT_COMMITTER_DATE": momento})
        self.con_llave = ["-c", "credential.helper=", "-c", "credential.helper=" + AYUDANTE]

    def __enter__(self):
        if self.run(["init", "-q", "--bare", self.entorno["GIT_DIR"]]).returncode:
            raise Fallo("git init falló")
        return self

    def __exit__(self, *_):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run(self, argumentos, entrada=None, remoto=False):
        return subprocess.run(["git", *(self.con_llave if remoto else []), *argumentos], input=entrada,
                              capture_output=True, env=self.entorno, timeout=ESPERA)

    def error(self, r):
        return r.stderr.decode("utf-8", "replace").strip()[-200:]

    def punta(self):
        """El commit de la punta remota, ya traído, o None si el repositorio está vacío."""
        r = self.run(["ls-remote", self.url, "refs/heads/main"], remoto=True)
        if r.returncode:
            raise Fallo(f"no se alcanzó {self.repo} con git: {self.error(r)}")
        if not r.stdout.strip():
            return None
        r = self.run(["fetch", "-q", "--depth", "1", self.url, "refs/heads/main"], remoto=True)
        if r.returncode:
            raise Fallo(f"no se pudo leer la punta de {self.repo}: {self.error(r)}")
        return self.run(["rev-parse", "FETCH_HEAD"]).stdout.decode().strip()

    def blobs(self, archivos, escribir):
        """{ruta relativa: sha} de los archivos, con hash-object en una sola llamada."""
        if not archivos:
            return {}
        entrada = "".join(str(ruta) + "\n" for _, ruta in archivos).encode("utf-8")
        r = self.run(["hash-object", *(["-w"] if escribir else []), "--no-filters", "--stdin-paths"],
                     entrada=entrada)
        shas = r.stdout.decode().split()
        if r.returncode or len(shas) != len(archivos):
            raise Fallo("git no leyó los archivos del vault")
        return {rel: sha for (rel, _), sha in zip(archivos, shas)}

    def arbol_remoto(self, commit):
        r = self.run(["ls-tree", "-r", "-z", commit])
        if r.returncode:
            raise Fallo("git no leyó el árbol remoto")
        arbol = {}
        for registro in r.stdout.split(b"\0"):
            if registro:
                meta, rel = registro.split(b"\t", 1)
                arbol[rel.decode("utf-8")] = meta.split()[2].decode()
        return arbol


class Fallo(Exception):
    pass


def subir_arbol(repo, llave, archivos, autor, mensaje, primera):
    """(commit o None si ya estaba al día). Dos intentos si otra máquina subió en medio."""
    for intento in (1, 2):
        with Git(repo, llave, autor) as g:
            base = g.punta()
            if base is None and primera is False:
                raise Fallo(f"{repo} está vacío: la primera subida a la vista pide --primera, con el sí "
                            "de la persona")
            shas = g.blobs(archivos, escribir=True)
            registros = b"".join(b"100644 " + sha.encode() + b"\t" + rel.encode("utf-8") + b"\0"
                                 for rel, sha in shas.items())
            if g.run(["update-index", "-z", "--add", "--index-info"], entrada=registros).returncode:
                raise Fallo("git no armó el árbol")
            arbol = g.run(["write-tree"]).stdout.decode().strip()
            if base and g.run(["rev-parse", base + "^{tree}"]).stdout.decode().strip() == arbol:
                return None
            r = g.run(["commit-tree", arbol, *(["-p", base] if base else [])], entrada=mensaje.encode("utf-8"))
            if r.returncode:
                raise Fallo("git no armó el commit")
            commit = r.stdout.decode().strip()
            r = g.run(["push", "-q", g.url, f"{commit}:refs/heads/main"], remoto=True)
            if not r.returncode:
                return commit
            rechazo = g.error(r)
            if intento == 2 or "rejected" not in rechazo and "fetch first" not in rechazo:
                raise Fallo(f"git no subió a {repo}: {rechazo}")
    raise Fallo(f"git no subió a {repo}")


def comparar(vault, repo, llave, a_la_vista):
    """{faltan, sobran, distintos}: el vault contra la punta remota."""
    suben, _ = seleccion(vault, a_la_vista)
    if not a_la_vista:
        con_llave = {rel for rel, _, _ in llaves_dentro(suben)}
        suben = [(rel, ruta) for rel, ruta in suben if rel not in con_llave]
    with Git(repo, llave) as g:
        base = g.punta()
        remoto = g.arbol_remoto(base) if base else {}
        local = g.blobs(suben, escribir=False)
    return {"faltan": sorted(set(local) - set(remoto)),
            "sobran": sorted(set(remoto) - set(local)),
            "distintos": sorted(r for r in set(local) & set(remoto) if local[r] != remoto[r])}


# --- órdenes --------------------------------------------------------------------------------

def toca_comprobar(repo):
    ruta = ruta_comprobado(repo)
    try:
        hecho = datetime.datetime.fromisoformat(ruta.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return True
    return datetime.datetime.now(datetime.timezone.utc) - hecho > datetime.timedelta(days=DIAS_COMPROBAR)


def anotar_comprobado(repo):
    ruta = ruta_comprobado(repo)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds") + "\n",
                    encoding="utf-8")


def cmd_subir(a):
    salida = {"repo": a.repo, "modo": "a-la-vista" if a.a_la_vista else "respaldo", "subido": False}
    if a.a_la_vista and a.respaldo and a.respaldo.lower() == a.repo.lower():
        salida["error"] = "a la vista va en un repositorio aparte del respaldo, nunca en el mismo"
        return 3, salida
    llave, problema = buscar_llave(a.repo)
    if problema:
        salida["error"] = problema
        return 3, salida
    if a.a_la_vista:
        datos, problema = repo_de(a.repo, llave)
    else:
        problema = repo_cerrado(a.repo, llave)
    if problema:
        salida["error"] = problema
        return 3, salida
    suben, omitidos = seleccion(a.vault, a.a_la_vista)
    if a.a_la_vista:
        try:
            buscados = terminos_no_sale(a.no_sale)
        except OSError as e:
            salida["error"] = f"--no-sale: {e}"
            return 3, salida
        hallazgos = barrido_plantilla.barrer_textos(
            ((rel, barrido_plantilla.leer(ruta)) for rel, ruta in suben), buscados)
        if hallazgos:
            salida["hallazgos"] = hallazgos
            salida["error"] = (f"el barrido encontró {len(hallazgos)} cosa(s) que no deben salir: no se "
                               "subió nada. Se corrige la nota, o se marca con `a-la-vista: no`")
            return 3, salida
    else:
        con_llave = llaves_dentro(suben)
        quitar = {rel for rel, _, _ in con_llave}
        suben = [(rel, ruta) for rel, ruta in suben if rel not in quitar]
        omitidos += [(rel, f"renglón {n}: {clase}") for rel, n, clase in con_llave]
    salida["archivos"] = len(suben)
    salida["omitidos"] = [{"archivo": r, "razon": z} for r, z in omitidos]
    hoy = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    mensaje = f"cierre {hoy}" + (f" · {a.instancia}" if a.instancia else "") + "\n"
    try:
        commit = subir_arbol(a.repo, llave, suben, a.autor, mensaje,
                             primera=a.primera if a.a_la_vista else None)
    except (Fallo, OSError, subprocess.SubprocessError) as e:
        salida["error"] = str(e) if isinstance(e, Fallo) else f"git falló: {e.__class__.__name__}"
        return 3, salida
    salida["subido"] = commit is not None
    if commit:
        salida["commit"] = commit
    if toca_comprobar(a.repo):
        try:
            dif = comparar(a.vault, a.repo, llave, a.a_la_vista)
        except (Fallo, OSError, subprocess.SubprocessError) as e:
            salida["comprobar"] = {"error": str(e)}
        else:
            salida["comprobar"] = dif
            if not any(dif.values()):
                anotar_comprobado(a.repo)
            else:
                salida["error"] = "la comprobación encontró diferencias entre el vault y el repositorio"
                return 3, salida
    return 0, salida


def cmd_comprobar(a):
    salida = {"repo": a.repo}
    llave, problema = buscar_llave(a.repo)
    if problema:
        salida["error"] = problema
        return 3, salida
    try:
        dif = comparar(a.vault, a.repo, llave, a.a_la_vista)
    except (Fallo, OSError, subprocess.SubprocessError) as e:
        salida["error"] = str(e) if isinstance(e, Fallo) else f"git falló: {e.__class__.__name__}"
        return 3, salida
    salida.update(dif)
    if any(dif.values()):
        return 1, salida
    anotar_comprobado(a.repo)
    return 0, salida


def cmd_restaurar(a):
    salida = {"repo": a.repo, "carpeta": str(a.carpeta)}
    if a.carpeta.exists() and (not a.carpeta.is_dir() or any(a.carpeta.iterdir())):
        salida["error"] = f"{a.carpeta} tiene contenido: restaurar solo escribe en una carpeta vacía"
        return 3, salida
    llave, problema = buscar_llave(a.repo)
    if problema:
        salida["error"] = problema
        return 3, salida
    try:
        with Git(a.repo, llave) as g:
            base = g.punta()
            if base is None:
                raise Fallo(f"{a.repo} está vacío: no hay nada que restaurar")
            if g.run(["read-tree", base]).returncode:
                raise Fallo("git no leyó el árbol")
            a.carpeta.mkdir(parents=True, exist_ok=True)
            r = g.run([f"--work-tree={a.carpeta.resolve()}", "checkout-index", "-a", "-f"])
            if r.returncode:
                raise Fallo(f"git no escribió los archivos: {g.error(r)}")
            salida["commit"] = base
            salida["archivos"] = len(g.arbol_remoto(base))
    except (Fallo, OSError, subprocess.SubprocessError) as e:
        salida["error"] = str(e) if isinstance(e, Fallo) else f"git falló: {e.__class__.__name__}"
        return 3, salida
    return 0, salida


def texto(orden, codigo, s):
    renglones = []
    if s.get("error"):
        renglones.append(f"No se hizo: {s['error']}")
    for h in s.get("hallazgos", []):
        renglones.append(f"  {h['archivo']}:{h['renglon']}: {h['clase']} · {h['que']}")
    if orden == "subir" and not s.get("error"):
        renglones.append(f"{s['repo']} ({s['modo']}): " + (f"subido, commit {s['commit'][:7]}, "
                         f"{s['archivos']} archivos" if s["subido"] else "ya estaba al día"))
    for o in s.get("omitidos", []):
        renglones.append(f"  no subió {o['archivo']}: {o['razon']}")
    dif = s.get("comprobar") if orden == "subir" else (s if orden == "comprobar" else None)
    if dif:
        if dif.get("error") and orden == "subir":
            renglones.append(f"La comprobación no se pudo hacer: {dif['error']}")
        elif not dif.get("error"):
            cuentas = {k: len(dif.get(k, [])) for k in ("faltan", "sobran", "distintos")}
            if any(cuentas.values()):
                renglones.append("Comprobado, con diferencias: " + " · ".join(f"{v} {k}" for k, v in cuentas.items()))
                for k in ("faltan", "sobran", "distintos"):
                    renglones += [f"  {k}: {r}" for r in dif.get(k, [])]
            else:
                renglones.append("Comprobado: el repositorio es igual al vault.")
    if orden == "restaurar" and not s.get("error"):
        renglones.append(f"Restaurado {s['repo']} ({s['commit'][:7]}, {s['archivos']} archivos) en "
                         f"{s['carpeta']}. Desde ahí se sigue como con /vuelamind-join.")
    return "\n".join(renglones)


class Args:
    pass


def leer_args(argv):
    """Args o un texto de error. Sin argparse, para que el error de uso salga en español."""
    uso = ("uso: respaldo_git.py subir <vault> <cuenta>/<repo> [--a-la-vista [--primera] "
           "[--respaldo <cuenta>/<repo>] [--no-sale <archivo>]] [--autor <nombre>] [--instancia <nombre>] [--json]\n"
           "     respaldo_git.py comprobar <vault> <cuenta>/<repo> [--a-la-vista] [--json]\n"
           "     respaldo_git.py restaurar <cuenta>/<repo> <carpeta-vacía> [--json]")
    a = Args()
    a.json = a.a_la_vista = a.primera = False
    a.respaldo = a.no_sale = a.instancia = None
    a.autor = "vuelamind"
    sueltos = []
    i = 0
    con_valor = {"--respaldo": "respaldo", "--no-sale": "no_sale", "--autor": "autor", "--instancia": "instancia"}
    while i < len(argv):
        x = argv[i]
        if x in ("--json", "--a-la-vista", "--primera"):
            setattr(a, x[2:].replace("-", "_"), True)
        elif x in con_valor:
            if i + 1 >= len(argv):
                return None, f"{x} pide un valor\n{uso}"
            setattr(a, con_valor[x], argv[i + 1])
            i += 1
        elif x.startswith("--"):
            return None, f"no conozco {x}\n{uso}"
        else:
            sueltos.append(x)
        i += 1
    if not sueltos or sueltos[0] not in ("subir", "comprobar", "restaurar") or len(sueltos) != 3:
        return None, uso
    a.orden = sueltos[0]
    if a.orden == "restaurar":
        a.repo, a.carpeta = sueltos[1], pathlib.Path(sueltos[2])
    else:
        a.vault, a.repo = pathlib.Path(sueltos[1]), sueltos[2]
        if not a.vault.is_dir():
            return None, f"no es una carpeta: {a.vault}"
    for r in (a.repo, a.respaldo):
        if r is not None and not REPO.match(r):
            return None, f"no es <cuenta>/<repo>: {r}"
    if a.orden != "subir" and (a.primera or a.respaldo or a.no_sale or a.instancia):
        return None, f"esas opciones son de subir\n{uso}"
    if not a.a_la_vista and (a.primera or a.respaldo or a.no_sale):
        return None, f"--primera, --respaldo y --no-sale son de --a-la-vista\n{uso}"
    return a, None


def main(argv):
    a, problema = leer_args(argv)
    if problema:
        print(problema, file=sys.stderr)
        return 2
    codigo, salida = {"subir": cmd_subir, "comprobar": cmd_comprobar, "restaurar": cmd_restaurar}[a.orden](a)
    salida["herramienta"] = f"respaldo_git {VERSION}"
    print(json.dumps(salida, ensure_ascii=False) if a.json else texto(a.orden, codigo, salida))
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
