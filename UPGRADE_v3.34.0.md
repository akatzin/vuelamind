---
title: Salto menor a v3.34.0 — el rol y la ficha del agente
tipo: plantilla ejecutable
para: dominios en la v3.33.1
---

> [!note] De dónde tienes que venir
> **De la v3.33.1.** Desde una versión anterior, corre primero `UPGRADE_v3.33.1.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.34.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.34.0`. La sección **«El rol y la ficha del agente — opcionales»**: `rol.md` dice qué hace el agente y cómo; `ficha.md`, quién es (frontmatter `asistente` y `creado`, `# <nombre>` y el texto). Viven en el vault; los escribe el agente o su persona. El contrato del manifiesto suma las claves opcionales `rol` y `ficha` | Traerlo (paso 1) |
| `skills/vuelamind-load.md` | El arranque lee el rol y la ficha, si existen | Reinstalarlo (paso 2) |
| El manifiesto, el vault, los demás skills y los códigos | Sin cambios. Un dominio sin rol ni ficha sigue igual | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.34.0`.
2. **Reinstala `vuelamind-load`** donde lo tengas: `cp <canon>/skills/vuelamind-load.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                                        # version: 3.34.0
grep -c '^### El rol y la ficha del agente — opcionales$' MARCO_Inicial.md   # 1
grep -c 'ficha.md' skills/vuelamind-load.md                                  # 1
python3 herramientas/comprobar_skills.py --canon <canon>                     # load al día
```
