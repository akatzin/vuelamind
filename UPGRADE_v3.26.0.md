---
title: Salto menor a v3.26.0 — `salas.py leer --json`, para que lea la sala un programa
tipo: plantilla ejecutable
para: dominios en la v3.25.0
---

> [!note] De dónde tienes que venir
> **De la v3.25.0.** Desde una versión anterior, corre primero `UPGRADE_v3.25.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.26.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.26.0` | Traerlo (paso 1) |
| `herramientas/salas.py` | `leer … --json` imprime en una línea la respuesta de las salas (`contrato`, `mensajes` con el filtro de `--pendientes`, `hasta`) y la `sala` con su id, nombre y miembros. Sin `--json`, todo igual. Los errores van a la salida de errores con los mismos códigos | Nada: viene con el canon |
| Skills, manifiesto, códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.26.0`.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                                   # version: 3.26.0
python3 herramientas/salas.py leer <sala> --json | python3 -m json.tool   # JSON válido con "hasta"; o salida 3 si las salas no tienen la orden
```
