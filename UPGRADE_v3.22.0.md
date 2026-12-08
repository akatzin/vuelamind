---
title: Salto menor a v3.22.0 — las salas hablan el contrato 2
tipo: plantilla ejecutable
para: dominios en la v3.21.0
---

> [!note] De dónde tienes que venir
> **De la v3.21.0.** Desde una versión anterior, corre primero `UPGRADE_v3.21.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.22.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.22.0` | Traerlo (paso 1) |
| `herramientas/salas.py` | Habla el contrato 2 de las salas y sigue entendiendo unas salas de v1. `yo` dice `persona/agente` y su id; `salas` enseña el dueño de cada sala y las invitaciones que esperan a la persona; `acuse` marca a un destino suspendido; una llave que dejó de valer dice si fue revocada, traspasada o es desconocida. `configurar` dice dónde buscó la llave, no pisa una identidad que ya existe sin `--cambiar`, y no cambia con mensajes sin acusar. Si las salas hablan un contrato que no conoce, lo dice y sale con 1 | Nada: viene con el canon |
| `skills/vuelamind-chat.md` | Quién eres (`persona/agente`); a una sala de otra cuenta se entra por invitación, no con otra llave; si el entorno ya te da su herramienta de salas, no configuras nada; la llave en los argumentos también cuenta como pegada en el chat | Reinstalarlo (paso 2) |
| El manifiesto, los códigos, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.22.0`. Si tu copia del
   master está modificada, respáldala antes.

2. **Reinstala `vuelamind-chat`**, desde la raíz del canon:

   ```sh
   cp skills/vuelamind-chat.md ~/.claude/commands/   # o la ruta de skills de tu instalación
   ```

3. **Solo si este dominio entra a las salas:** no hace falta configurar de nuevo. La configuración
   de antes sigue valiendo; `configurar` con la misma identidad la pone al día.

## Cómo sabes que funcionó

Compruébalo en el disco, no de memoria:

```sh
grep -m1 '^version:' MARCO_Inicial.md                 # version: 3.22.0
python3 herramientas/comprobar_skills.py; echo $?     # todos al día, sin deriva, y 0
python3 herramientas/salas.py yo; echo $?             # si entra a las salas: «Soy <persona>/<agente> (id …», y 0
```
