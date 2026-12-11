---
title: Salto menor a v3.27.0 — «Inicializa colmena»
tipo: plantilla ejecutable
para: dominios en la v3.26.0
---

> [!note] De dónde tienes que venir
> **De la v3.26.0.** Desde una versión anterior, corre primero `UPGRADE_v3.26.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.27.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.27.0`. Nueva sección «La frase de arranque», al empezar la Fase 0: *«Inicializa colmena»*, o lo mismo en otro idioma, mide la carpeta, pide idioma y nombre, escribe el `LEEME.md` de la raíz y crea `<raíz>/<Nombre>/`, donde la persona inicializa la primera casa. Cualquier otro arranque sigue el flujo de siempre | Traerlo (paso 1) |
| Skills, herramientas, manifiesto, códigos, contrato de las salas, `ALMA.md` y el vault | Sin cambios | Nada |

Un dominio que ya vive no cambia: la frase solo cuenta al nacer.

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.27.0`.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md          # version: 3.27.0
grep -c 'Inicializa colmena' MARCO_Inicial.md  # 2 o más
```
