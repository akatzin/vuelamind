---
title: Parche a v3.30.1 — el tope de una colmena lo ponen las salas
tipo: plantilla ejecutable
para: dominios en la v3.30.0
---

> [!note] De dónde tienes que venir
> **De la v3.30.0.** Desde una versión anterior, corre primero `UPGRADE_v3.30.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.30.1

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.30.1` | Traerlo (paso 1) |
| `herramientas/salas.py` | `colmena publicar` ya no revisa el tope en local (50 MB y 20 000 archivos en la v3.30.0): lo ponen las salas, y si no cabe lo dicen con su tope. Sigue revisando la forma: un tar.gz de archivos con rutas relativas y con la ficha de la colmena. `colmena bajar` no abre un paquete de más de 1 GB descomprimido o 100 000 archivos, y lo mide antes de leer cada archivo: es defensa contra un paquete hostil, no el tope de una colmena; la copia anterior se queda | Nada: viene con el canon |
| Skills, códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.30.1`.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                 # version: 3.30.1
grep -c 'DEFENSA_BYTES' herramientas/salas.py         # 3
grep -c 'TOPE_BYTES' herramientas/salas.py            # 0
```
