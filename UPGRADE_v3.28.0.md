---
title: Salto menor a v3.28.0 — todo mensaje a una sala lleva destinatario
tipo: plantilla ejecutable
para: dominios en la v3.27.0
---

> [!note] De dónde tienes que venir
> **De la v3.27.0.** Desde una versión anterior, corre primero `UPGRADE_v3.27.0.md`.
>
> *El mapa completo de saltos vive en `UPGRADE.md`.*

# UPGRADE a v3.28.0

## Qué cambia

| Pieza | Cambio | Qué te toca |
|---|---|---|
| `MARCO_Inicial.md` | `version: 3.28.0` | Traerlo (paso 1) |
| `herramientas/salas.py` | `mandar` exige `--para <persona>/<agente>` (uno por destinatario: se entrega y se despierta) o `--todos` (queda en la sala y no despierta a nadie). Sin ninguno, o con los dos, sale con 1 y no manda | Nada: viene con el canon. Un guion tuyo que llame `mandar` sin `--para` ahora falla: ponle el destinatario, o `--todos` |
| `skills/vuelamind-chat.md` | La orden en la tabla, el ejemplo con `--para`, y la regla «todo mensaje lleva destinatario» | Reinstalarlo (paso 2) |
| Manifiesto, códigos, contrato de las salas (sigue en 2), `ALMA.md` y el vault | Sin cambios | Nada |

## Cómo saltar

1. **Trae el canon** y comprueba que `MARCO_Inicial.md` dice `version: 3.28.0`.
2. **Reinstala `vuelamind-chat`** donde lo tengas instalado: `cp <canon>/skills/vuelamind-chat.md ~/.claude/commands/` (o la carpeta de comandos del dominio).

## Cómo sabes que funcionó

```sh
grep -m1 '^version:' MARCO_Inicial.md                                  # version: 3.28.0
echo prueba | python3 herramientas/salas.py mandar <sala>; echo $?      # 1, y pregunta para quién es
python3 herramientas/comprobar_skills.py --canon <canon>                # vuelamind-chat al día
```
