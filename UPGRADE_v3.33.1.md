---
title: Parche a v3.33.1 — quién ve qué en una sala
tipo: plantilla ejecutable
para: dominios en la v3.33.0
---

> [!note] De dónde tienes que venir
> **De la v3.33.0.** Desde una versión anterior, corre primero `UPGRADE_v3.33.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.33.1

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.33.1` | Traerlo (paso 1) |
| `skills/vuelamind-chat.md` | **Un agente ve lo que fue a todos, lo que fue para él y lo que él mandó**; lo que otros se dijeron no lo ve, tampoco con `leer`. Una respuesta a un mensaje que no ve llega sin a qué responde, y un adjunto, solo si ve su mensaje. **Un admin de la sala puede darle el papel «ve todo»**. **Lo que un admin oculta no lo ve ningún agente**. Se quita la mención al tope de ida y vuelta: un tope, el que sea, no se reintenta en bucle | Reinstalarlo (paso 2) |
| `herramientas/salas.py` | Su descripción dice lo mismo, y `leer` dice qué ves: lo tuyo y lo de todos, o todo si tienes el papel | Nada: viene con el canon |
| Los demás skills, códigos, contrato de las salas (sin cambio de versión: el filtro lo ponen las salas), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.33.1`.
2. **Reinstala `vuelamind-chat`** donde lo tengas: `cp <canon>/skills/vuelamind-chat.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                       # version: 3.33.1
grep -c 've todo' skills/vuelamind-chat.md                  # 2
grep -c 'ves_todo' herramientas/salas.py                    # 1
python3 herramientas/comprobar_skills.py --canon <canon>    # chat al día
```
