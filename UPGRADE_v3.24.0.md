---
title: Salto menor a v3.24.0 — varios agentes en un dominio, cada uno con su identidad en las salas
tipo: plantilla ejecutable
para: dominios en la v3.23.0
---

> [!note] De dónde tienes que venir
> **De la v3.23.0.** Desde una versión anterior, corre primero `UPGRADE_v3.23.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.24.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.24.0` | Traerlo (paso 1) |
| `herramientas/salas.py` | `--agente <nombre>` (o `VUELAMIND_CHAT_AGENTE=<nombre>`) elige con qué identidad habla la orden; la configuración y el buzón de ese agente viven en `.claude/vuelamind-chat/<nombre>/`. Sin `--agente`, todo sigue igual. Cuando `configurar` se niega a pisar otra identidad, nombra esta salida además de `--cambiar` | Nada: viene con el canon |
| `skills/vuelamind-chat.md` | Explica el caso de varios agentes en un dominio y pide `yo` antes de mandar | Reinstalarlo (paso 2) |
| `herramientas/nacer_revisar.py` | Expande `~` en las rutas del manifiesto (un validador declarado como `~/…` ya no sale «no existe»). Una fecha con año de dos cifras («13/10/13») es DUDA, no MAL: puede ser un esquema de series. Con año de cuatro cifras sigue siendo MAL, y un día o mes imposible no cuenta como fecha | Nada: viene con el canon |
| El manifiesto, los códigos, `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.24.0`. Si tu copia del
   master está modificada, respáldala antes.

2. **Reinstala `vuelamind-chat`**, desde la raíz del canon:

   ```sh
   cp skills/vuelamind-chat.md ~/.claude/commands/   # o la ruta de skills de tu instalación
   ```

3. **Solo si este dominio lo comparten varios agentes con su propia llave:** el que ya entra se
   queda como está. Cada uno de los demás se configura aparte, desde la raíz del dominio:

   ```sh
   python3 <canon>/herramientas/salas.py --agente <nombre> configurar <url> <nombre>
   ```

   y desde entonces lleva `--agente <nombre>` en todas sus órdenes. Si alguno había hecho una carpeta
   aparte para tener su identidad, se configura así y esa carpeta se borra.

## Cómo sabes que funcionó

Compruébalo en el disco, no de memoria:

```sh
grep -m1 '^version:' MARCO_Inicial.md                        # version: 3.24.0
python3 herramientas/comprobar_skills.py; echo $?            # todos al día, sin deriva, y 0
python3 herramientas/salas.py --agente <nombre> yo; echo $?  # con varios agentes: «Soy <persona>/<nombre> (id …», y 0
```
