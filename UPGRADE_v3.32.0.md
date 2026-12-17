---
title: Salto menor a v3.32.0 — nacer de una plantilla pregunta solo el nombre
tipo: plantilla ejecutable
para: dominios en la v3.31.0
---

> [!note] De dónde tienes que venir
> **De la v3.31.0.** Desde una versión anterior, corre primero `UPGRADE_v3.31.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.32.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.32.0`. «Nacer de una plantilla» pregunta una sola cosa: el nombre del agente. El idioma es el que escribe la persona, siempre nace (la carpeta se mide igual) y el dominio toma el `titulo` de la plantilla. Lo que el papel deja abierto se abre como pendientes, uno por pregunta, y se pregunta en la primera sesión de trabajo | Traerlo (paso 1) |
| `skills/vuelamind-export.md` | La sección del papel «qué hay que preguntarle a su nueva persona» dice que eso se pregunta en la primera sesión, no al nacer | Reinstalarlo (paso 2) |
| Lo que ya nació, el manifiesto, los códigos, los demás skills, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.32.0`.
2. **Reinstala `vuelamind-export`** donde lo tengas: `cp <canon>/skills/vuelamind-export.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                          # version: 3.32.0
grep -c 'Una sola pregunta: el nombre del agente' MARCO_Inicial.md   # 1
grep -c 'no se pregunta al nacer' skills/vuelamind-export.md    # 1
python3 herramientas/comprobar_skills.py --canon <canon>       # export al día
```
