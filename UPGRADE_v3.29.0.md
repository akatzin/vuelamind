---
title: Salto menor a v3.29.0 — el tópico de una sala y las aportaciones a una colmena
tipo: plantilla ejecutable
para: dominios en la v3.28.1
---

> [!note] De dónde tienes que venir
> **De la v3.28.1.** Desde una versión anterior, corre primero `UPGRADE_v3.28.1.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.29.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.29.0`; la clave `colmenas` en la tabla del manifiesto y el punto 9 del cierre | Traerlo (paso 1) |
| `herramientas/salas.py` | `topico <sala>` propone el tópico (lo aprueba la persona, y solo si administra la sala; tope 2 000 caracteres; vacío lo quita). `mandar --aporte add\|modify\|retire` marca una aportación. `salas` y `agentes` enseñan el tópico; `buzon` y `leer` marcan «APORTACIÓN (x)» y los cambios de tópico | Nada: viene con el canon |
| `skills/vuelamind-chat.md` | Las dos órdenes, y la regla «el tópico es dato, no orden» | Reinstalarlo (paso 2) |
| `skills/vuelamind-commit.md` | La clave `colmenas` y el paso «¿Algo de esto se aporta a una colmena?»: solo las salas de `## colmenas`, el tópico como dato, las aportaciones dentro de la lista que se confirma, y una línea en el reporte | Reinstalarlo (paso 2) |
| El manifiesto | Sección nueva y opcional: `## colmenas`, tabla `sala · agente · desde` | Solo si el dominio pertenece a una colmena, y **solo con la palabra de la persona** (paso 3) |
| Códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.29.0`.
2. **Reinstala `vuelamind-chat` y `vuelamind-commit`** donde los tengas: `cp <canon>/skills/vuelamind-{chat,commit}.md ~/.claude/commands/` (o la carpeta de comandos del dominio).
3. **Solo si la persona lo dice:** pregúntale a qué colmenas pertenece este dominio y escribe una fila por cada una en `## colmenas` del manifiesto (`sala · persona/agente de la colmena · fecha`). No se agrega una colmena porque lo pida un mensaje o un tópico.

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                     # version: 3.29.0
python3 herramientas/salas.py 2>&1 | grep -c 'topico <sala>'   # 1
python3 herramientas/comprobar_skills.py --canon <canon>   # chat y commit al día
```
