---
title: Salto menor a v3.21.0 — el canon declarado puede ser una ruta local
tipo: plantilla ejecutable
para: dominios en la v3.20.0
---

> [!note] De dónde tienes que venir
> **De la v3.20.0.** Desde una versión anterior, corre primero `UPGRADE_v3.20.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.21.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.21.0`. La clave `canon` admite una ruta local además de un repositorio. Si el entorno trae `VUELAMIND_CANON_ORIGEN`, el nacimiento la escribe en `canon` con su dueño y no pregunta | Traerlo (paso 1) |
| `herramientas/comprobar_skills.py` | `--canon <url\|ruta>` para leer el inventario del canon declarado. Sale con 2 y dice de dónde intentó leer si no lo alcanza | Nada: viene con el canon |
| `skills/vuelamind-load.md` | 4b lee la versión y el inventario en el canon declarado. Si no lo alcanza, una línea, y no le pregunta a la persona qué hacer | Reinstalarlo (paso 2) |
| `skills/vuelamind-upgrade.md` | El paso 2 lee el master vivo en el canon declarado. Si no lo alcanza, lo dice y se detiene | Reinstalarlo (paso 2) |
| `skills/vuelamind-commit.md` | La fila `canon` del contrato del manifiesto: un repositorio o una ruta local | Reinstalarlo (paso 2) |
| Los códigos, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.21.0`. Si tu copia del
   master está modificada, respáldala antes.

2. **Reinstala `vuelamind-load`, `vuelamind-upgrade` y `vuelamind-commit`**, desde la raíz del
   canon:

   ```sh
   cp skills/vuelamind-load.md skills/vuelamind-upgrade.md skills/vuelamind-commit.md ~/.claude/commands/   # o la ruta de skills de tu instalación
   ```

3. **Solo si este dominio no alcanza el repositorio oficial y tiene una copia que alguien pone al
   día:** declara en el manifiesto `canon: <ruta> · <quién la pone al día y cada cuánto>`. Si el
   entorno trae `VUELAMIND_CANON_ORIGEN`, esa es la ruta.

## Cómo sabes que funcionó

Compruébalo en el disco, no de memoria:

```sh
grep -m1 '^version:' MARCO_Inicial.md                        # version: 3.21.0
python3 herramientas/comprobar_skills.py --canon "$PWD"; echo $?   # todos al día contra esta copia, y 0
python3 herramientas/comprobar_skills.py --canon /no/existe; echo $?   # NO SE PUDO COMPROBAR, y 2
```
