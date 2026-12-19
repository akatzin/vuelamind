#!/usr/bin/env python3
"""Busca en una plantilla lo que es del contenido y no del método, antes de empacarla.

Una plantilla lleva el método de un agente, no lo que sabe de su gente (`/vuelamind-export
--plantilla`). No corrige nada: enseña cada hallazgo con archivo y renglón, y la persona decide.

    python3 barrido_plantilla.py <vault> <carpeta-de-la-plantilla> [--extra <archivo>] [--json]

Busca, en cada archivo de la carpeta de la plantilla:

  nombre    un nombre propio del vault: una palabra con mayúscula que aparece en el vault y que
            no es del vocabulario del canon (sus .md, en todos sus idiomas). Sale de más: lo
            que sobra lo descarta la persona.
  correo    cualquier correo, menos los de dominios de ejemplo (example.*, .invalid, .test).
  teléfono  nueve dígitos o más seguidos, con espacios, guiones, puntos o paréntesis entre
            ellos, que no sean una fecha.
  llave     lo que parece una llave: de las salas, `sk-`, de GitHub, AWS, Google o Slack, o una
            llave privada. Dice la clase, nunca el valor.

--extra suma términos, uno por renglón (los nombres del equipo que la persona quiera añadir). Lo
buscado no se escribe en ningún archivo: en `PLANTILLA.md` van solo las cuentas que da --json.

Salidas: 0 = sin hallazgos · 1 = hallazgos (los dice) · 2 = error de uso
"""
import json
import pathlib
import re
import sys
import unicodedata

VERSION = "1"
CANON = pathlib.Path(__file__).resolve().parent.parent

LETRA_MAY = "A-ZÁÉÍÓÚÑÜÀÈÌÒÙÂÊÎÔÛÇÄËÏÖ"
LETRA_MIN = "a-záéíóúñüàèìòùâêîôûçäëïöß"
NOMBRE = re.compile(rf"(?<![\w@./])[{LETRA_MAY}][{LETRA_MIN}]{{2,}}(?:-[{LETRA_MAY}][{LETRA_MIN}]+)?(?![\w@])")
PALABRA = re.compile(r"\w+", re.UNICODE)
CORREO = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
DE_EJEMPLO = re.compile(r"@(?:[\w-]+\.)*(?:example\.(?:com|org|net)|[\w-]+\.invalid|[\w-]+\.test)$", re.I)
TELEFONO = re.compile(r"(?<![\w.])\+?\(?\d[\d ().-]{7,}\d(?![\w])")
FECHA = re.compile(r"\d{4}-\d{2}-\d{2}")
LLAVES = [
    ("llave de las salas", re.compile(r"\bvmx_[A-Za-z0-9_-]{20,}")),
    ("llave sk-", re.compile(r"\bsk-(?:ant-|or-|proj-)?[A-Za-z0-9_-]{20,}")),
    ("token de GitHub", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})")),
    ("llave de AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("llave de Google", re.compile(r"\bAIza[0-9A-Za-z_-]{35}")),
    ("token de Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("llave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]


def nfc(texto):
    return unicodedata.normalize("NFC", texto)


def leer(ruta):
    return nfc(ruta.read_bytes().decode("utf-8", errors="replace"))


def textos(carpeta):
    """(ruta relativa, texto) de cada archivo, sin seguir enlaces y sin .git."""
    for ruta in sorted(carpeta.rglob("*")):
        rel = ruta.relative_to(carpeta)
        if ".git" in rel.parts or ruta.is_symlink() or not ruta.is_file():
            continue
        yield rel.as_posix(), leer(ruta)


def vocabulario_del_canon():
    palabras = set()
    for ruta in CANON.rglob("*.md"):
        if ".git" in ruta.relative_to(CANON).parts:
            continue
        palabras.update(p.lower() for p in PALABRA.findall(leer(ruta)))
    return palabras


def terminos(vault, extra):
    """{término en minúsculas: clase} de lo que se busca. No sale de la sesión."""
    vocabulario = vocabulario_del_canon()
    buscados = {}
    for _, texto in textos(vault):
        for m in NOMBRE.findall(texto):
            if m.lower() not in vocabulario:
                buscados.setdefault(m.lower(), "nombre")
        for m in CORREO.findall(texto):
            if not DE_EJEMPLO.search(m):
                buscados[m.lower()] = "correo"
    for linea in extra:
        t = nfc(linea.strip())
        if t:
            buscados[t.lower()] = "correo" if "@" in t else "nombre"
    return buscados


def barrer(plantilla, buscados):
    return barrer_textos(textos(plantilla), buscados)


def barrer_textos(pares, buscados):
    """Hallazgos en cada (ruta relativa, texto). Lo usa también respaldo_git.py."""
    nombres = [t for t, c in buscados.items() if c == "nombre"]
    patron = (re.compile(r"(?<!\w)(?:" + "|".join(re.escape(t) for t in sorted(nombres, key=len, reverse=True))
                         + r")(?!\w)", re.I) if nombres else None)
    hallazgos = []
    for rel, texto in pares:
        for n, linea in enumerate(texto.splitlines(), 1):
            for clase, p in LLAVES:
                if p.search(linea):
                    hallazgos.append({"archivo": rel, "renglon": n, "clase": "llave", "que": clase})
                    break
            for m in CORREO.findall(linea):
                if not DE_EJEMPLO.search(m):
                    hallazgos.append({"archivo": rel, "renglon": n, "clase": "correo", "que": m})
            for m in TELEFONO.findall(linea):
                if sum(ch.isdigit() for ch in m) >= 9 and not FECHA.search(m):
                    hallazgos.append({"archivo": rel, "renglon": n, "clase": "teléfono", "que": m.strip()})
            if patron:
                sin_correos = CORREO.sub(" ", linea)
                for m in patron.findall(sin_correos):
                    hallazgos.append({"archivo": rel, "renglon": n, "clase": "nombre", "que": m})
    return hallazgos


def main(argv):
    como_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    extra = []
    if "--extra" in argv:
        i = argv.index("--extra")
        if i + 1 >= len(argv):
            print("--extra pide un archivo", file=sys.stderr)
            return 2
        try:
            extra = pathlib.Path(argv[i + 1]).read_text(encoding="utf-8").splitlines()
        except OSError as e:
            print(f"--extra: {e}", file=sys.stderr)
            return 2
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 2:
        print("uso: barrido_plantilla.py <vault> <carpeta-de-la-plantilla> [--extra <archivo>] [--json]",
              file=sys.stderr)
        return 2
    vault, plantilla = (pathlib.Path(a) for a in argv)
    for p in (vault, plantilla):
        if not p.is_dir():
            print(f"no es una carpeta: {p}", file=sys.stderr)
            return 2
    if plantilla.resolve() == vault.resolve() or vault.resolve() in plantilla.resolve().parents:
        print("la plantilla no se arma dentro del vault: se barrería a sí misma", file=sys.stderr)
        return 2
    buscados = terminos(vault, extra)
    hallazgos = barrer(plantilla, buscados)
    if como_json:
        print(json.dumps({"buscados": len(buscados), "hallazgos": hallazgos,
                          "herramienta": f"barrido_plantilla {VERSION}"}, ensure_ascii=False))
    else:
        for h in hallazgos:
            print(f"  {h['archivo']}:{h['renglon']}: {h['clase']} · {h['que']}")
        print(f"{len(buscados)} términos del vault buscados · {len(hallazgos)} hallazgo(s)"
              + ("" if hallazgos else " · sin hallazgos"))
    return 1 if hallazgos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
