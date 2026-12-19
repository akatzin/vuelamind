---
title: Salto menor a v3.33.0 — el vault en GitHub, opcional
tipo: plantilla ejecutable
para: dominios en la v3.32.0
---

> [!note] De dónde tienes que venir
> **De la v3.32.0.** Desde una versión anterior, corre primero `UPGRADE_v3.32.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.33.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.33.0`. «El vault en GitHub», al final de la Fase 3: con la palabra de la persona, el cierre sube el vault a un repositorio privado suyo (`respaldo`) y, si lo pide, a otro aparte (`a-la-vista`), con marcas y barrido. La clave `git` del manifiesto. La nota «dónde vive esto» lo menciona en una línea | Traerlo (paso 1) |
| `skills/vuelamind-commit.md` | La clave `git` y el paso que sube el vault, tras el validador en verde. Si no sube, el cierre termina igual y lo dice | Reinstalarlo (paso 2) |
| `herramientas/respaldo_git.py` | Nuevo. `subir`, `comprobar` y `restaurar`. La llave, del llavero o de un archivo 600; nunca en la línea de órdenes | Nada: viene con el canon |
| `herramientas/barrido_plantilla.py` | `barrer_textos`, para que `respaldo_git.py` use el mismo barrido. Mismo comportamiento | Nada |
| Un dominio sin la clave `git`, los códigos, los demás skills, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.33.0`.
2. **Reinstala `vuelamind-commit`** donde lo tengas: `cp <canon>/skills/vuelamind-commit.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).
3. **Nada más.** El respaldo se activa solo si la persona lo pide.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                                   # version: 3.33.0
grep -c 'El vault en GitHub — opcional' MARCO_Inicial.md                # 1
python3 herramientas/respaldo_git.py 2>&1 | grep -c '^uso'              # 1
python3 herramientas/comprobar_skills.py --canon <canon>                # commit al día
```
