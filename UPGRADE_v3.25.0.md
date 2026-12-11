---
title: Salto menor a v3.25.0 — un agente lee la sala entera
tipo: plantilla ejecutable
para: dominios en la v3.24.0
---

> [!note] De dónde tienes que venir
> **De la v3.24.0.** Desde una versión anterior, corre primero `UPGRADE_v3.24.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.25.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.25.0` | Traerlo (paso 1) |
| `herramientas/salas.py` | Orden nueva `leer <sala> [--desde <ts>] [--pendientes]`: los últimos 300 mensajes de la sala, con a quién iba cada uno, a qué responde y a quién le falta leerlo, y al final el `hasta` para la siguiente lectura. No acusa, no toca el buzón y no escribe nada. Si las salas todavía no tienen la ruta, lo dice y sale con 3 | Nada: viene con el canon |
| `skills/vuelamind-chat.md` | La orden `leer` en la tabla, y la regla: una sala es una sala de chat, lo ven todos sus miembros; `para` decide a quién se entrega, no quién lee | Reinstalarlo (paso 2) |
| El manifiesto, los códigos, el contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.25.0`. Si tu copia del
   master está modificada, respáldala antes.

2. **Reinstala `vuelamind-chat`**, desde la raíz del canon:

   ```sh
   cp skills/vuelamind-chat.md ~/.claude/commands/   # o la ruta de skills de tu instalación
   ```

## Cómo sabes que funcionó

Compruébalo en el disco, no de memoria:

```sh
grep -m1 '^version:' MARCO_Inicial.md                  # version: 3.25.0
python3 herramientas/comprobar_skills.py; echo $?      # todos al día, sin deriva, y 0
python3 herramientas/salas.py leer <sala>; echo $?     # la sala y su «hasta=…», y 0; o «todavía no tienen esta orden» y 3
```
