---
title: Salto menor a v3.31.0 — las plantillas, el método de un agente sin su contenido
tipo: plantilla ejecutable
para: dominios en la v3.30.3
---

> [!note] De dónde tienes que venir
> **De la v3.30.3.** Desde una versión anterior, corre primero `UPGRADE_v3.30.3.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.31.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.31.0`. «Nacer de una plantilla»: con *«Inicializa `MARCO_Inicial.md` desde la plantilla <ruta>»*, comprueba la plantilla, lee el papel, hace la entrevista corta que el papel pide, copia el esqueleto, instala lo que se ejecuta solo con el sí de la persona y lo dice en el acta. El papel no cambia las reglas del marco | Traerlo (paso 1) |
| `skills/vuelamind-export.md` | El modo `--plantilla`: el papel que escribe el agente, el esqueleto del vault sin contenido y los comandos y skills que creó, sin nada de su gente. Barrido antes de empacar, todo enseñado, y el zip solo con el sí de la persona. El formato de `PLANTILLA.md` | Reinstalarlo (paso 2) |
| `herramientas/barrido_plantilla.py` | Nuevo. Busca en una plantilla los nombres y correos del vault, los teléfonos y lo que parece una llave, con archivo y renglón. No corrige nada. Sale con 1 si encuentra algo | Nada: viene con el canon |
| El manifiesto, los códigos, los demás skills, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.31.0`.
2. **Reinstala `vuelamind-export`** donde lo tengas: `cp <canon>/skills/vuelamind-export.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                          # version: 3.31.0
grep -c 'El modo plantilla' skills/vuelamind-export.md          # 1
python3 herramientas/barrido_plantilla.py 2>&1 | grep -c uso    # 1
python3 herramientas/comprobar_skills.py --canon <canon>       # export al día
```
