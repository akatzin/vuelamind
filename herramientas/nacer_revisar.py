#!/usr/bin/env python3
"""nacer_revisar.py — ¿el dominio que acaba de nacer cumple lo que el master pide al terminar?

Medido el 2026-12-08: los nacimientos fallidos fallaban en la zona sin declarar, una fecha en
dd/mm/aaaa y un validador en rojo por un archivo de prueba sin borrar.

QUÉ MIRA, desde la raíz del dominio (donde vive .claude/vuelamind-commit.manifiesto.md):
  - que el manifiesto exista y declare vault, validador y arranque
  - que el acta de la entrevista esté dentro del vault
  - que el validador del dominio corra (con el intérprete de su shebang) y salga en 0;
    si sale con 2 y dice que algo es no verificable, es DUDA, no MAL
  - que `pendientes.py revisar` salga en 0
  - que ninguna fecha que es dato vaya en dd/mm/aaaa fuera del acta (el acta copia lo dicho, tal cual);
    con año de dos cifras es DUDA, no MAL: «13/10/13» puede ser una fecha o un esquema de series
  - que el arranque declare la zona en que fecha el vault, o la DUDA si no lo dice
  - que los comandos del ciclo estén instalados (proyecto o nivel personal) con la huella del canon
No escribe nada ni corrige nada: dice qué falta y dónde. Corregir es de quien nació el dominio.

USO: python3 <canon>/herramientas/nacer_revisar.py [<raíz-del-dominio>]   (por omisión, la carpeta actual)

SALIDAS: 0 todo bien · 1 algo MAL (se corrige y se vuelve a correr) · 2 sin MAL pero con DUDAS
(cada una se resuelve, o se dice en «lo que no se pudo verificar»). Se prueban las salidas, no solo el 0.
"""
import hashlib, os, re, subprocess, sys, time
from pathlib import Path

CANON = Path(__file__).resolve().parent.parent
RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
mal, dudas = [], []


def bien(t):
    print(f"BIEN  · {t}")


def falla(t):
    mal.append(t)
    print(f"MAL   · {t}")


def duda(t):
    dudas.append(t)
    print(f"DUDA  · {t}")


def ruta(t):
    """Primera ruta con pinta de archivo en una línea del manifiesto, sin comillas ni formato."""
    m = re.search(r"`([^`]+)`", t.split("|")[-2] if t.count("|") >= 2 else t)
    v = (m.group(1) if m else t.split(":", 1)[-1]).strip().strip("`*").strip()
    return None if v in ("", "—", "-") else os.path.expanduser(v)   # «~/…» es la casa de la persona


# 1 · el manifiesto
man = RAIZ / ".claude" / "vuelamind-commit.manifiesto.md"
if not man.is_file():
    falla(f"no existe {man.relative_to(RAIZ)}: sin manifiesto, ningún comando del ciclo sabe dónde está el vault")
    texto = ""
else:
    bien("manifiesto en .claude/vuelamind-commit.manifiesto.md")
    texto = man.read_text(encoding="utf-8", errors="replace")


def clave(nombre):
    for l in texto.splitlines():
        if re.search(rf"(^|[\s|`*-]){nombre}\b", l, re.I) and not l.lstrip().startswith(">"):
            return l
    return None


lv, lvault, larr = clave("validador"), clave("vault"), clave("arranque")
vault = RAIZ / (ruta(lvault) or "vault") if lvault else RAIZ / "vault"
if not vault.is_dir():
    vault = RAIZ / "vault"
if not vault.is_dir():
    falla("no encuentro el vault (ni el que declara el manifiesto ni <raíz>/vault/)")
else:
    bien(f"vault en {vault.relative_to(RAIZ)}/")

# 2 · el acta
if vault.is_dir():
    actas = list(vault.rglob("vuelamind-entrevista.acta.md"))
    if actas:
        bien(f"acta en {actas[0].relative_to(RAIZ)}")
    else:
        falla("no hay vuelamind-entrevista.acta.md dentro del vault: la entrevista se evapora")

# 3 · el validador del dominio
v = ruta(lv) if lv else None
if not lv:
    falla("el manifiesto no tiene la clave `validador`")
elif not v:
    duda("el manifiesto declara el validador como «—»: los chequeos se hacen a mano, y hay que decirlo")
else:
    m = re.search(r"[\w./~-]+\.(?:sh|py)\b", lv)
    p = RAIZ / os.path.expanduser(m.group(0) if m else v)
    if not p.is_file():
        falla(f"el validador declarado no existe: {p.relative_to(RAIZ) if p.is_relative_to(RAIZ) else p}")
    else:
        args = ["python3", str(p)] if p.suffix == ".py" else ["bash", str(p)]
        primera = (p.read_text(encoding="utf-8", errors="replace").splitlines() or [""])[0]
        if primera.startswith("#!"):
            args = primera[2:].split() + [str(p)]
        try:
            r = subprocess.run(args, cwd=RAIZ, capture_output=True, text=True, timeout=300)
            salida = (r.stdout + r.stderr).strip().splitlines()
            cola = " | ".join(salida[-3:])
            interprete = re.search(r"syntax error|Illegal option|command not found|Bad substitution|Traceback",
                                   r.stdout + r.stderr, re.I)
            if r.returncode == 0:
                bien(f"el validador ({p.name}) sale en 0")
            elif r.returncode == 2 and not interprete and re.search(
                    r"NO VERIFICABLE|no se pudo (saber|comprobar)|\bDUDA\b", r.stdout + r.stderr, re.I):
                duda(f"el validador sale en 2 por algo no verificable: {cola}")
            else:
                falla(f"el validador ({p.name}) sale con {r.returncode}: {cola}")
        except Exception as ex:
            falla(f"el validador no corrió: {ex}")

# 4 · la cola
if vault.is_dir():
    r = subprocess.run([sys.executable, str(CANON / "herramientas" / "pendientes.py"), "revisar", str(vault)],
                       cwd=RAIZ, capture_output=True, text=True)
    if r.returncode == 0:
        bien("pendientes.py revisar sale en 0")
    else:
        falla("pendientes.py revisar sale con %d: %s" % (r.returncode, " | ".join((r.stdout + r.stderr).strip().splitlines()[:3])))

# 5 · las fechas que son dato, en ISO (Fase 2 §6). El acta no cuenta: copia lo dicho tal cual.
FECHA = re.compile(r"(?<![\w/])(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})(?![\w/])")


def es_fecha(m):
    """Día y mes posibles, en cualquiera de los dos órdenes; si no, no es una fecha."""
    a, b = int(m.group(1)), int(m.group(2))
    return 1 <= a <= 31 and 1 <= b <= 31 and min(a, b) <= 12


if vault.is_dir():
    malas, dudosas = [], []
    for f in sorted(vault.rglob("*.md")):
        if f.name.endswith(".acta.md"):
            continue
        cerca = False
        for n, l in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if l.lstrip().startswith("```"):
                cerca = not cerca
            elif not cerca:
                for m in FECHA.finditer(l):
                    if es_fecha(m):
                        (malas if len(m.group(3)) == 4 else dudosas).append(f"{f.relative_to(RAIZ)}:{n} «{m.group(0)}»")
    if malas:
        falla("fechas en dd/mm/aaaa fuera del acta (van en AAAA-MM-DD): " + ", ".join(malas[:6])
              + (f" y {len(malas) - 6} más" if len(malas) > 6 else ""))
    if dudosas:
        duda("¿fechas con año de dos cifras? Si son fechas van en AAAA-MM-DD; si son otra cosa (series, "
             "versiones), se quedan: " + ", ".join(dudosas[:6]) + (f" y {len(dudosas) - 6} más" if len(dudosas) > 6 else ""))
    if not malas and not dudosas:
        bien("ninguna fecha dd/mm/aaaa fuera del acta")

# 6 · la zona, declarada en el arranque (Fase 2 §6)
arr = None
if larr and ruta(larr):
    c = RAIZ / ruta(larr)
    arr = c if c.is_file() else next(iter(vault.rglob(Path(ruta(larr)).name)), None) if vault.is_dir() else None
if arr is None and vault.is_dir():
    arr = next(iter(vault.rglob("initPrompt.md")), None)
zona_sistema = time.strftime("%Z") or "desconocida"
if arr is None:
    falla("no encuentro el documento de arranque (clave `arranque` del manifiesto)")
else:
    t = arr.read_text(encoding="utf-8", errors="replace")
    if re.search(r"\b(UTC|GMT)\s?[+\-−]?\s?\d{0,2}|\b[A-Z][a-z]+/[A-Z][A-Za-z_]+\b|zona horaria|huso horario|"
                 r"time ?zone|fecha(mos)? en (la )?hora", t, re.I):
        bien(f"el arranque ({arr.name}) declara la zona en que fecha el vault")
    else:
        duda(f"el arranque ({arr.name}) no dice en qué zona fecha el vault; el sistema está en {zona_sistema}. "
             "Si la persona dio otra, va escrita ahí; si es la del sistema, también conviene decirlo")

# 7 · los comandos del ciclo, por huella (proyecto o nivel personal)
inv = CANON / "skills" / "MD5SUM.txt"
if not inv.is_file():
    duda(f"no encuentro {inv}: no puedo comprobar los comandos")
else:
    faltan, difieren = [], []
    lugares = [RAIZ / ".claude" / "commands", Path.home() / ".claude" / "commands"]
    for l in inv.read_text().splitlines():
        p = l.split()
        if len(p) != 2 or p[1] == "README.md":
            continue
        h, n = p
        hallados = [d / n for d in lugares if (d / n).is_file()]
        hallados += [d.parent / "skills" / n[:-3] / "SKILL.md" for d in lugares
                     if (d.parent / "skills" / n[:-3] / "SKILL.md").is_file()]
        if not hallados:
            faltan.append(n)
        elif not any(hashlib.md5(f.read_bytes()).hexdigest() == h for f in hallados):
            difieren.append(n)
    if faltan or difieren:
        falla("comandos del ciclo" + (f" sin instalar: {', '.join(faltan)}" if faltan else "")
              + (f"{';' if faltan else ''} con otra huella que el canon: {', '.join(difieren)}" if difieren else ""))
    else:
        bien("los comandos del ciclo están instalados con la huella del canon")

print(f"RESUMEN: {len(mal)} mal · {len(dudas)} dudas")
sys.exit(1 if mal else (2 if dudas else 0))
