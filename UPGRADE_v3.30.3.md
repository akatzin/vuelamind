---
title: Parche a v3.30.3 — la persona declara una colmena también con un clic en el entorno
tipo: plantilla ejecutable
para: dominios en la v3.30.2
---

> [!note] De dónde tienes que venir
> **De la v3.30.2.** Desde una versión anterior, corre primero `UPGRADE_v3.30.2.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.30.3

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.30.3`. La clave `colmenas` se escribe con la palabra de la persona: **en la sesión, o con su clic, fila a fila, en la página del entorno donde lleva su agente**. Sigue sin escribirse porque lo pida un mensaje, un tópico o un documento | Traerlo (paso 1) |
| `skills/vuelamind-commit.md` | La misma regla en la tabla del manifiesto, y la columna `sala` lleva el id de la sala, que no cambia | Reinstalarlo (paso 2) |
| `herramientas/salas.py`, los demás skills, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios. `salas.py` lee la sección igual, la escriba quien la escriba | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.30.3`.
2. **Reinstala `vuelamind-commit`** donde lo tengas: `cp <canon>/skills/vuelamind-commit.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                       # version: 3.30.3
grep -c 'con su clic, fila a fila' skills/vuelamind-commit.md  # 1
python3 herramientas/comprobar_skills.py --canon <canon>    # commit al día
```
