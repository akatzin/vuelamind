---
title: Salto menor a v3.27.0 — «Inicializa colmena», y los papeles que viven en paquetes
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
| `MARCO_Inicial.md` | `version: 3.27.0`. «La frase de arranque», al empezar la Fase 0: *«Inicializa colmena»*, en cualquier idioma, manda a `HIVE.md` del paquete `vmp-hive`; sin el paquete, se dice y se detiene. Cualquier otro arranque sigue igual | Traerlo (paso 1) |
| `MARCO_Inicial.md`, «Los papeles de un agente» | Columna nueva «Dónde está»: canon o el paquete que trae el papel. `vigia` pasa a ser el vigilante de `vmp-watchers`; entra `colmena`, de `vmp-hive` | Nada, salvo una herramienta que lea la tabla: la columna nueva va al final |
| `WATCHER.md` | Retirado: queda un aviso. Juzgar lo que entra a un repositorio es el objeto de un dominio, no un papel | Si tu dominio lo cita, quita la cita o apúntala a tu propio vault |
| `README.md` y `readme/` | El párrafo que remitía a `WATCHER.md` dice que lo que entra lo juzga el dueño del canon | Nada |
| Skills, herramientas, manifiesto, códigos, contrato de las salas, `ALMA.md` y el vault | Sin cambios | Nada |

Un dominio que ya vive no cambia: la frase de arranque solo cuenta al nacer.

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.27.0`.
2. **Busca citas a `WATCHER.md`** en tu vault y tus comandos: `grep -rln 'WATCHER.md' <vault> .claude/`.
   Lo que encuentres lo decides tú: quitarlo, o copiar a tu vault lo que te sirva del documento
   anterior (está en la historia del canon).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md          # version: 3.27.0
grep -c 'Inicializa colmena' MARCO_Inicial.md  # 2 o más
grep -c '| `colmena` |' MARCO_Inicial.md       # 1
```
