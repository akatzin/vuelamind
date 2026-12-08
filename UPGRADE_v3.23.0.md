---
title: Salto menor a v3.23.0 — el nacimiento corre su lista antes de decir que terminó
tipo: plantilla ejecutable
para: dominios en la v3.22.0
---

> [!note] De dónde tienes que venir
> **De la v3.22.0.** Desde una versión anterior, corre primero `UPGRADE_v3.22.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.23.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.23.0`. El «Resumen de la inicialización» manda correr `herramientas/nacer_revisar.py` antes del mensaje final, corregir todo MAL y resolver o decir cada DUDA | Traerlo (paso 1) |
| `herramientas/nacer_revisar.py` | Nuevo. Comprueba en el disco lo mecánico de un dominio recién nacido: manifiesto, acta, validador y cola en verde, fechas que son dato en ISO fuera del acta, zona declarada en el arranque, y comandos del ciclo con la huella del canon. Sale 0 bien, 1 MAL, 2 solo DUDAS | Nada: viene con el canon |
| Los skills, el manifiesto, los códigos, `ALMA.md` y el vault | Sin cambios | Nada |

Un dominio ya nacido no tiene que hacer nada más. Si quiere, puede correr la herramienta una vez
y leer lo que dice. No reescribe nada.

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.23.0`. Si tu copia del
   master está modificada, respáldala antes.

## Cómo sabes que funcionó

Compruébalo en el disco, no de memoria:

```sh
grep -m1 '^version:' MARCO_Inicial.md                       # version: 3.23.0
python3 herramientas/nacer_revisar.py <raíz-del-dominio>; echo $?   # una línea por chequeo, el RESUMEN, y 0, 1 o 2
```
