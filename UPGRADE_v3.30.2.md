---
title: Parche a v3.30.2 — la copia de una colmena que pone el entorno lleva marca
tipo: plantilla ejecutable
para: dominios en la v3.30.1
---

> [!note] De dónde tienes que venir
> **De la v3.30.1.** Desde una versión anterior, corre primero `UPGRADE_v3.30.1.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.30.2

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.30.2` | Traerlo (paso 1) |
| `herramientas/salas.py` | **La copia que pone el entorno** —un enlace, o una carpeta con la marca `.entorno`— `colmena bajar` no la baja ni la borra, tampoco al dejar de ser miembro o de estar declarada: es del entorno. Cada quien borra lo suyo. **Un paquete con `.entorno` en la raíz se rechaza**, al publicar y al bajar: esa marca no la trae un vault, y con ella una colmena congelaría la copia de un miembro | Nada: viene con el canon |
| `skills/vuelamind-chat.md` | `colmena bajar` nombra la marca `.entorno` | Reinstalarlo (paso 2) |
| Los demás skills, códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.30.2`.
2. **Reinstala `vuelamind-chat`** donde lo tengas: `cp <canon>/skills/vuelamind-chat.md
   ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                       # version: 3.30.2
grep -c 'def del_entorno' herramientas/salas.py             # 1
python3 herramientas/comprobar_skills.py --canon <canon>    # chat al día
```
