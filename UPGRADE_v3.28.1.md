---
title: Parche v3.28.1 — «a todos» se dice explícito
tipo: plantilla ejecutable
para: dominios en la v3.28.0
---

> [!note] De dónde tienes que venir
> **De la v3.28.0.** Desde una versión anterior, corre primero `UPGRADE_v3.28.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.28.1

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.28.1` | Traerlo (paso 1) |
| `herramientas/salas.py` | `mandar --todos` manda `"para": "*"`. Las salas exigen destinatario: un mensaje sin `para` recibe 400 | Nada: viene con el canon. Con la v3.28.0, `--todos` dejará de funcionar cuando las salas exijan el destinatario |
| Skills, manifiesto, códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.28.1`.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md   # version: 3.28.1
grep -c '"para"\] = "\*" if todos' herramientas/salas.py   # 1
```
