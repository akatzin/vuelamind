# El salto de versión — cómo se sube un dominio vivo a la línea base vigente

Los parches del día a día **no pasan por aquí**: llegan por el arranque, uno a uno, y
cada dominio los juzga contra su evidencia. Este documento es para otra cosa — el salto
a una **versión mayor** de la plantilla, que es un acto raro, con ceremonia propia, y que
se ejecuta con `/vuelamind-upgrade` desde dentro del dominio que sube.

> [!important] Son DOS upgrades distintos, y confundirlos cuesta
> **El de MÁQUINA** re-instala el ciclo desde el canon — el paso de huella del acto de
> sumarse, sin ceremonia: la instancia no se re-declara ni repite entrevista.
>
> **El de DOMINIO es adherirse al canon**, y su delta es enumerable y chico: el
> manifiesto gana las claves que le falten (`canon`, `aportar_a`), la semilla del libro
> de errores se refresca a la vigente, entra una fila al registro —*"vN por adhesión al
> canon"*— y las copias locales viejas del master **se archivan con fecha: no se migran,
> no se quedan como trampas**. Lo que NO migra es el contenido: folios, decisiones,
> bitácora y acta **se quedan donde viven**. Un upgrader de contenido solo hace falta si
> la estructura del vault cambió entre líneas base — y eso se mide, no se supone.

## Qué necesita una versión mayor para estar liberada

Junto al master deben existir **tres piezas**: el documento del salto (`UPGRADE_v<N>.md`),
sus huellas (`HUELLAS.md`) y su matriz de incorporación. **Sin ellas, la versión no está
liberada: está a medias**, y el comando de upgrade lo reporta así en vez de improvisar.
Una mayor anunciada sin upgrader publicado le promete a los dominios viejos un camino que
no existe.

## El procedimiento, en orden

1. **Asegura el deshacer ANTES de tocar nada.** La réplica no es deshacer (lección 49):
   toma una copia o snapshot del directorio del dominio en una capa que no obedezca a
   ningún replicador, y comprueba que se puede leer. El primer salto de un dominio es
   exactamente el tipo de accidente para el que esa capa existe.
2. **Abre sesión DENTRO del dominio que sube.** El upgrade escribe registro y memorias,
   y desde fuera aterrizan en el sitio equivocado. No se corre desde otra casa.
3. **Corre `/vuelamind-upgrade`.** Localiza el marco por el manifiesto (o pregunta),
   compara versiones, y localiza el documento del salto. Si la versión ya es la vigente,
   termina ahí — los parches del día no son de este camino.
4. **Deja que el preflight mande.** Aborta —con opciones, no con drama— si el dominio no
   está sano: copia del master editada a mano, registro inconsistente, validador en rojo,
   un salto anterior a medias. **Un preflight que aborta no es un fallo del upgrade: es
   el upgrade midiendo antes de escribir.** Se corrige lo que señale y se vuelve a correr.
5. **Herencia en bloque, con lista visible.** Los parches incorporados a la línea nueva
   se heredan de golpe; el humano aparta los que quiera revisar. Lo ya pospuesto o
   descartado por este dominio **no se pisa en silencio**.
6. **Reemplazo con huella verificada.** La plantilla nueva entra y se comprueba por
   huella recalculada — no por el código de salida del comando de copia. Las copias
   viejas se archivan con fecha.
7. **Cierra con el validador del dominio en VERDE.** Un salto que deja el instrumento
   gritando no terminó. Y la fila del registro — *"vN por adhesión al canon"*, con
   fecha — es lo que permite que el siguiente salto sepa desde dónde parte.

## La primera vez que se corra, va a doler — y eso es parte del plan

El camino v2→v3 **no se ha ejecutado nunca**: la regla está escrita y el caso de
ejecución está declarado pendiente en el propio corpus. Quien lo corra primero lo paga —
y lo que pague son **parches**: cada tropiezo real del salto es exactamente el material
que este método convierte en corrección para el siguiente. Córrelo con calma, con el
deshacer del paso 1 comprobado, y escribe lo que duela.

## Estado de los saltos

> [!important] Este mapa vive AQUÍ y no en los upgraders, y la razón es una regla
> **Un `UPGRADE_v<N>.md` es de su versión y muere con su salto**: sella la huella de SU
> plantilla y no debe hablar de lo que vino después. Si cada uno llevara el mapa completo,
> **cada versión nueva dejaría obsoletos a todos los anteriores**, y nadie vuelve a abrirlos
> para corregirlos.
>
> Medido en este mismo canon: el documento de la v3.4 avisaba de que *«el buzón que la v3.5
> promete todavía no existe»*. Era cierto al publicarlo y **envejeció solo**, sin que nadie lo
> tocara. Lleva lápida.
>
> **Cada upgrader declara solo SU precondición** —de dónde tienes que venir, que es un hecho
> sobre sí mismo— y **el mapa hacia adelante se mantiene en este documento**, que no muere con
> ninguna versión.

### La cadena de los saltos menores de la línea base v3

```
  v3.0 ──┬── v3.4  el canal        RETIRADO en la v3.9.2 (2026-10-12)
         │
         ├── v3.5 ──▶ v3.6 ──▶ v3.7 ──▶ v3.8 ──▶ v3.9 ──▶ v3.9.1 ──▶ v3.9.2 ──▶ v3.9.3 ──▶ v3.10.0 ──▶ v3.10.1 ──▶ v3.10.2 ──▶ v3.10.3 ──▶ v3.10.4 ──▶ v3.11.0 ──▶ v3.12.0 ──▶ v3.12.1 ──▶ v3.13.0 ──▶ v3.13.1 ──▶ v3.13.2 ──▶ v3.14.0 ──▶ v3.15.0 ──▶ v3.16.0 ──▶ v3.17.0 ──▶ v3.18.0 ──▶ v3.19.0 ──▶ v3.20.0 ──▶ v3.21.0 ──▶ v3.22.0 ──▶ v3.23.0 ──▶ v3.24.0 ──▶ v3.25.0 ──▶ v3.26.0 ──▶ v3.27.0 ──▶ v3.28.0 ──▶ v3.28.1 ──▶ v3.29.0 ──▶ v3.30.0 ──▶ v3.30.1 ──▶ v3.30.2 ──▶ v3.30.3 ──▶ v3.31.0 ──▶ v3.32.0 ──▶ v3.33.0 ──▶ v3.33.1 ──▶ v3.34.0
         │
         └──────────────────────────────────────────────────────────────────▶ v3.9.3 ──▶ v3.10.0 ──▶ v3.10.1 ──▶ v3.10.2 ──▶ v3.10.3 ──▶ v3.10.4 ──▶ v3.11.0 ──▶ v3.12.0 ──▶ v3.12.1 ──▶ v3.13.0 ──▶ v3.13.1 ──▶ v3.13.2 ──▶ v3.14.0 ──▶ v3.15.0 ──▶ v3.16.0 ──▶ v3.17.0 ──▶ v3.18.0 ──▶ v3.19.0 ──▶ v3.20.0 ──▶ v3.21.0 ──▶ v3.22.0 ──▶ v3.23.0 ──▶ v3.24.0 ──▶ v3.25.0 ──▶ v3.26.0 ──▶ v3.27.0 ──▶ v3.28.0 ──▶ v3.28.1 ──▶ v3.29.0 ──▶ v3.30.0 ──▶ v3.30.1 ──▶ v3.30.2 ──▶ v3.30.3 ──▶ v3.31.0 ──▶ v3.32.0 ──▶ v3.33.0 ──▶ v3.33.1 ──▶ v3.34.0   sin pasar por la v3.5
```

> [!important] Las versiones se comparan por segmentos, como enteros — nunca como decimales
> `3.9 < 3.9.1 < 3.10.0`. Leída como número, `3.10` es `3.1`: menor que `3.9`, y además choca con la
> «v3.1» revertida del linaje. Ningún código del marco compara versiones —lo hace quien lee—, así
> que la regla se escribe aquí. Y en el frontmatter, una versión con dos puntos (`3.9.1`) se lee
> como texto, que es lo que se quiere.
>
> **Y para que nadie la lea como decimal, una versión con un segmento de dos cifras se escribe
> siempre con sus tres segmentos:** `3.10.0`, nunca `3.10`.

**Por qué la v3.4 cuelga suelta:** los masters de la v3.6 en adelante **no nombran el canal ni
una vez**. Es una capacidad que vive en sus propios archivos.

**Por qué de la v3.5 a la v3.9.2 hay orden:** esos masters **nombran `/vuelamind-learn`**, que es
el artefacto que instala la v3.5. **Desde la v3.9.3 el master ya no lo nombra**: el buzón y el skill
se retiran, y a la v3.9.3 se llega desde cualquier v3.

> [!warning] EL MASTER ES ACUMULATIVO Y LOS ARTEFACTOS NO
> Traer el master de la versión más alta te da **todo el texto** de las anteriores — es un
> solo archivo. **No te da los skills, ni el código, ni las claves del manifiesto**, que viven
> fuera y se instalan salto a salto.
>
> **De ahí la ruta corta desde la v3.0: trae el master de la más alta y corre
> `UPGRADE_v3.9.3.md`**, que reinstala los comandos desde `skills/`, **y después
> `UPGRADE_v3.10.0.md`**, que vuelve a copiar `ALMA.md` e instala `vuelamind-export`.
> La v3.10.1 y la v3.10.3 solo piden traer el canon; la v3.10.2 y la v3.10.4 reinstalan `vuelamind-export`.
> La v3.11.0 reinstala `vuelamind-commit` y `vuelamind-join`.
> La v3.12.0 reinstala `vuelamind-commit`, `vuelamind-load` y `vuelamind-export`, y migra la cola con `herramientas/pendientes.py`.
> La v3.12.1 reinstala `vuelamind-export`.
> La v3.13.0 solo pide traer el canon.
> La v3.13.1 reinstala `vuelamind-commit`.
> La v3.13.2 reinstala `vuelamind-commit`.
> La v3.14.0 reinstala `vuelamind-commit`.
> La v3.15.0 reinstala `vuelamind-commit`.
> La v3.16.0 reinstala `vuelamind-commit` y `vuelamind-export`.
> La v3.17.0 reinstala `vuelamind-export` y crea `artefactos/` en el vault.
> La v3.18.0 solo pide traer el canon.
> La v3.19.0 solo pide traer el canon.
> La v3.20.0 instala `vuelamind-chat` y reinstala `vuelamind-load`.
> La v3.21.0 reinstala `vuelamind-load`, `vuelamind-upgrade` y `vuelamind-commit`.
> La v3.22.0 reinstala `vuelamind-chat`.
> La v3.23.0 solo pide traer el canon.
> La v3.24.0 reinstala `vuelamind-chat`.
> La v3.25.0 reinstala `vuelamind-chat`.
> La v3.26.0 solo pide traer el canon.
> La v3.27.0 solo pide traer el canon.
> La v3.28.0 reinstala `vuelamind-chat`.
> La v3.28.1 solo pide traer el canon.
> La v3.29.0 reinstala `vuelamind-chat` y `vuelamind-commit`.
> La v3.30.0 reinstala `vuelamind-chat`, `vuelamind-commit` y `vuelamind-export`.
> La v3.30.1 solo pide traer el canon.
> La v3.30.2 reinstala `vuelamind-chat`.
> La v3.30.3 reinstala `vuelamind-commit`.
> La v3.31.0 reinstala `vuelamind-export`.
> La v3.32.0 reinstala `vuelamind-export`.
> La v3.33.0 reinstala `vuelamind-commit`.
> La v3.33.1 reinstala `vuelamind-chat`.
> La v3.34.0 reinstala `vuelamind-load`.

| Salto | Documento | Estado |
|---|---|---|
| v2 → v3 | `UPGRADE_v3.md` | **Liberado y EJECUTADO** (2026-08-16). El primer salto real lo corrió el caso duro —huella huérfana derivada de un borrador nunca liberado— y pagó su deuda en la moneda prometida: tres defectos de instrumento encontrados corriéndolo, ninguno leyéndolo, los tres corregidos en la misma jornada. El preflight abortó dos veces y las dos tuvo razón |
| v3.0 → v3.4 | `UPGRADE_v3.4.md` | **Retirado en la v3.9.2** (2026-10-12) — el canal entre instancias se depreca y su código pasó a `deprecated/`. **No se corre**: instala piezas que ya no están |
| v3.0 → v3.5 | `UPGRADE_v3.5.md` | **Liberado** — el buzón de aprendizaje; retira el ciclo de parches por pull request. Menor. **No requiere la v3.4**. **Su buzón y su skill se retiran en la v3.9.3**: ya no hace falta correrlo |
| v3.5 → v3.6 | `UPGRADE_v3.6.md` | **Liberado** — la entrevista de nacimiento pasa de 25 preguntas a 15. Menor. **Requiere los artefactos de la v3.5** |
| v3.5 → v3.7 | `UPGRADE_v3.7.md` | **Liberado** — la regla dura de fechas. Menor. **Requiere los artefactos de la v3.5**; su master ya incluye la v3.6 |
| v3.5 → v3.8 | `UPGRADE_v3.8.md` | **Liberado** — cinco defectos de coherencia del propio master. Menor. **Requiere los artefactos de la v3.5**; no cambia ninguna regla ni ningún skill |
| v3.5 → v3.9 | `UPGRADE_v3.9.md` | **Liberado** — la señal cero (el nombre con el que llegó la carpeta), la identidad declarada en el frontmatter del panorama, y el acta de nacimiento mudada dentro del vault. Menor. **Requiere los artefactos de la v3.5**; su master ya incluye de la v3.6 a la v3.8. **Único salto menor que pide tocar el vault de un dominio ya nacido**: dos claves y un archivo que se mueve |
| v3.5 → v3.9.1 | `UPGRADE_v3.9.1.md` | **Liberado** — el cierre usa `vecinas.py` para el radio, la instantánea deja la carpeta temporal y distingue mudanzas, y el control remoto sale del canon. Menor. **Requiere los artefactos de la v3.5**; su master ya incluye de la v3.6 a la v3.9. **Pide reinstalar un skill** |
| v3.5 → v3.9.2 | `UPGRADE_v3.9.2.md` | **Liberado** — la mensajería entre instancias se depreca: `canal/` y el skill `vuelamind-mensajeria` pasan a `deprecated/` (de 11 skills a 10), y el master marca la nota de la v3.4 como retirada. Menor. **Requiere los artefactos de la v3.5**; su master ya incluye de la v3.6 a la v3.9.1 |
| v3.0 → v3.9.3 | `UPGRADE_v3.9.3.md` | **Liberado** — el aprendizaje es local (`vuelamind-learn` y el buzón se retiran), la réplica sale del canon y `vuelamind-accidente` se retira (de 10 skills a 8). La Fase 1 se renumera. Menor. **Ya no requiere la v3.5** |
| v3.9.3 → v3.10.0 | `UPGRADE_v3.10.0.md` | **Liberado** — el marco sin narrativa: el master dice el hecho y la regla, `ALMA.md` pasa a la 1.1 (el aprendizaje es local) y entra `vuelamind-export` (de 8 skills a 9). Menor. **Requiere la v3.9.3**; no cambia el manifiesto |
| v3.10.0 → v3.10.1 | `UPGRADE_v3.10.1.md` | **Liberado** — `comprobar_skills.py` sale con 1 también si falta un skill del inventario. Menor. **Requiere la v3.10.0**; solo se trae el canon |
| v3.10.1 → v3.10.2 | `UPGRADE_v3.10.2.md` | **Liberado** — `vuelamind-export` declara `alias` y `raiz_alias`: las rutas con que otra máquina nombra la misma pieza, como en una réplica. Menor. **Requiere la v3.10.1**; no cambia el manifiesto |
| v3.10.2 → v3.10.3 | `UPGRADE_v3.10.3.md` | **Liberado** — no cambia nada: es la versión de prueba del aviso de versión nueva. Menor. **Requiere la v3.10.2**; solo se trae el canon |
| v3.10.3 → v3.10.4 | `UPGRADE_v3.10.4.md` | **Liberado** — `vuelamind-export` marca los nombres del zip como UTF-8, verifica por nombre y no por conteo, y `se_ejecuta` lista todo archivo bajo `.claude/` menos el manifiesto, y `.mcp.json`. Menor. **Requiere la v3.10.3**; no cambia el manifiesto |
| v3.10.4 → v3.11.0 | `UPGRADE_v3.11.0.md` | **Liberado** — varias instancias en un dominio: el manifiesto las declara en `## instancias` y, con dos o más que escriben, el cierre lleva candado (`.cierre.lock/`). Menor. **Requiere la v3.10.4**; el manifiesto gana una sección opcional |
| v3.11.0 → v3.12.0 | `UPGRADE_v3.12.0.md` | **Liberado** — un archivo por pendiente con un índice generado, y `herramientas/pendientes.py revisar` sale con 1 si un cerrado se queda en abiertos o sin su párrafo. Menor. **Requiere la v3.11.0**; la cola se migra con `pendientes.py migrar` |
| v3.12.0 → v3.12.1 | `UPGRADE_v3.12.1.md` | **Liberado** — `vuelamind-export`: la entrada `canon` de `MIGRACION.md` declara el `origen` del clon y sus `alias`, y el barrido de rutas los busca. Menor. **Requiere la v3.12.0**; no cambia el manifiesto |
| v3.12.1 → v3.13.0 | `UPGRADE_v3.13.0.md` | **Liberado** — la escala de procedencia pasa a cinco marcas: entra **atestiguado** (lo viste, sin instrumento) entre medido y citado. Menor. **Requiere la v3.12.1**; solo se trae el canon |
| v3.13.0 → v3.13.1 | `UPGRADE_v3.13.1.md` | **Liberado** — el reporte del cierre termina con la instrucción de sesión limpia: `/clear` y luego `/vuelamind-load`. Menor. **Requiere la v3.13.0**; no cambia el manifiesto |
| v3.13.1 → v3.13.2 | `UPGRADE_v3.13.2.md` | **Liberado** — la línea final del cierre sale solo cuando el cierre terminó (paso 4 escrito, validador en verde, instantánea renovada, candado suelto) y no va seguida de nada. Menor. **Requiere la v3.13.1**; no cambia el manifiesto |
| v3.13.2 → v3.14.0 | `UPGRADE_v3.14.0.md` | **Liberado** — el cierre termina con el código `vuelamind:cierre-ok` en su propia línea, que no se traduce; la frase para la persona va en el idioma del dominio. Menor. **Requiere la v3.13.2**; no cambia el manifiesto |
| v3.14.0 → v3.15.0 | `UPGRADE_v3.15.0.md` | **Liberado** — el master lista los códigos `vuelamind:` y fija el bloque `vuelamind:opciones`; el paso 3 del cierre lo usa cuando la herramienta no tiene `AskUserQuestion`. Menor. **Requiere la v3.14.0**; no cambia el manifiesto |
| v3.15.0 → v3.16.0 | `UPGRADE_v3.16.0.md` | **Liberado** — el contrato del manifiesto suma `paquetes`: los paquetes premium instalados, con su versión. El export deja fuera sus archivos y se lleva solo la declaración. Menor. **Requiere la v3.15.0**; la clave es opcional |
| v3.16.0 → v3.17.0 | `UPGRADE_v3.17.0.md` | **Liberado** — el vault suma `artefactos/`: todo entregable (reporte, PDF, imagen, página) vive ahí con fila en `0_Artefactos.md`, y lo publicado conserva su original. Menor. **Requiere la v3.16.0**; no cambia el manifiesto |
| v3.17.0 → v3.18.0 | `UPGRADE_v3.18.0.md` | **Liberado** — la entrevista marca su tramo con `vuelamind:entrevista <tramo>` y su final con `vuelamind:entrevista-fin`, y el master suma «Los papeles de un agente»: la lista cerrada de papeles (`master`, `vigia`) con su documento. Menor. **Requiere la v3.17.0**; no cambia el manifiesto ni los skills |
| v3.18.0 → v3.19.0 | `UPGRADE_v3.19.0.md` | **Liberado** — la entrevista en voz alta: una pregunta por mensaje, cinco partes anunciadas, sin jerga del método, opciones obligatorias al elegir, aviso antes de construir, y un cierre corto con los avisos de privacidad primero y el traspaso según la herramienta. Menor. **Requiere la v3.18.0**; no cambia el manifiesto, los skills ni los códigos |
| v3.19.0 → v3.20.0 | `UPGRADE_v3.20.0.md` | **Liberado** — `/vuelamind-chat`: un agente entra a las salas con la URL y la llave que le da su persona, manda mensajes y lee su buzón, y acusa lo leído solo cuando ya está en su contexto; lo hace `herramientas/salas.py`, y `/vuelamind-load` avisa al arrancar si hay mensajes sin leer. Menor. **Requiere la v3.19.0**; no cambia el manifiesto ni los códigos |
| v3.20.0 → v3.21.0 | `UPGRADE_v3.21.0.md` | **Liberado** — la clave `canon` admite una ruta local; `/vuelamind-load`, `/vuelamind-upgrade` y `comprobar_skills.py --canon` leen la versión y el inventario en el canon declarado, y si no lo alcanzan lo dicen en una línea sin preguntarle a la persona. Si el entorno trae `VUELAMIND_CANON_ORIGEN`, el nacimiento la escribe en `canon`. Menor. **Requiere la v3.20.0**; no cambia los códigos |
| v3.21.0 → v3.22.0 | `UPGRADE_v3.22.0.md` | **Liberado** — las salas hablan el contrato 2: un agente es `persona/agente` con un id fijo, a una sala de otra cuenta se entra por invitación y no con otra llave, y revocar suspende sin sacar de las salas. `salas.py` lee `compatible`, enseña dueños e invitaciones, dice por qué una llave dejó de valer, y `configurar` dice dónde buscó la llave y no pisa una identidad sin `--cambiar`. Menor. **Requiere la v3.21.0**; no cambia el manifiesto ni los códigos |
| v3.22.0 → v3.23.0 | `UPGRADE_v3.23.0.md` | **Liberado** — el nacimiento corre `herramientas/nacer_revisar.py` antes del mensaje final: manifiesto, acta, validador y cola en verde, fechas en ISO fuera del acta, zona declarada en el arranque y comandos con la huella del canon; todo MAL se corrige y toda DUDA se resuelve o se dice. Menor. **Requiere la v3.22.0**; no cambia el manifiesto, los skills ni los códigos |
| v3.23.0 → v3.24.0 | `UPGRADE_v3.24.0.md` | **Liberado** — varios agentes con su propia llave comparten un dominio en las salas: `salas.py --agente <nombre>` (o `VUELAMIND_CHAT_AGENTE`) guarda la configuración y el buzón de cada uno en `.claude/vuelamind-chat/<nombre>/`, y `configurar` nombra esa salida cuando se niega a pisar otra identidad. `nacer_revisar.py` expande `~` en las rutas del manifiesto, y una fecha con año de dos cifras es DUDA y no MAL. Menor. **Requiere la v3.23.0**; no cambia el manifiesto ni los códigos |
| v3.24.0 → v3.25.0 | `UPGRADE_v3.25.0.md` | **Liberado** — `salas.py leer <sala>` enseña la sala entera a cualquier agente miembro: los últimos 300 mensajes, a quién iba cada uno y a quién le falta leerlo, sin acusar nada ni tocar el buzón (`--desde`, `--pendientes`). Una sala es una sala de chat: `para` decide a quién se entrega, no quién lee. Si las salas aún no tienen la ruta, lo dice. Menor. **Requiere la v3.24.0**; no cambia el manifiesto, los códigos ni el contrato (sigue en 2) |
| v3.25.0 → v3.26.0 | `UPGRADE_v3.26.0.md` | **Liberado** — `salas.py leer --json` da la respuesta de las salas tal cual, con el filtro de `--pendientes` y la sala, para que la lea un programa sin turno de agente. Los errores siguen yendo a la salida de errores, con los mismos códigos. Menor. **Requiere la v3.25.0**; no cambia skills, manifiesto, códigos ni contrato |
| v3.26.0 → v3.27.0 | `UPGRADE_v3.27.0.md` | **Liberado** — «Inicializa colmena» manda a `vmp-hive` (`HIVE.md`), no a la entrevista general. `WATCHER.md` se retira: juzgar lo que entra a un repositorio es el objeto de un dominio normal, no un papel. La tabla de papeles gana la columna «Dónde está»: `vigia` es el vigilante de `vmp-watchers` y `colmena` el de `vmp-hive`. Menor. **Requiere la v3.26.0**; no cambia skills, manifiesto, códigos ni contrato |
| v3.27.0 → v3.28.0 | `UPGRADE_v3.28.0.md` | **Liberado** — `salas.py mandar` exige destinatario: `--para <persona>/<agente>` (se entrega y despierta) o `--todos` (no despierta a nadie). Sin ninguno, sale con 1 y no manda. `vuelamind-chat` lo dice en su tabla y en sus reglas. Menor. **Requiere la v3.27.0**; reinstala `vuelamind-chat` |
| v3.28.0 → v3.28.1 | `UPGRADE_v3.28.1.md` | **Liberado** — `salas.py mandar --todos` manda `"para": "*"` explícito; las salas exigen destinatario y sin él contestan 400. Parche. **Requiere la v3.28.0**; no cambia skills, manifiesto, códigos ni contrato |
| v3.28.1 → v3.29.0 | `UPGRADE_v3.29.0.md` | **Liberado** — Tópico de sala y aportaciones. `salas.py`: `topico <sala>` (lo propone el agente y lo aprueba su persona, si administra la sala), `mandar --aporte add\|modify\|retire`, y `salas`, `agentes`, `buzon` y `leer` enseñan tópicos, cambios de tópico y aportaciones. Manifiesto: clave opcional `## colmenas`, que solo escribe la persona; el cierre lee el tópico solo de esas salas y propone ahí sus aportaciones dentro de la lista que se confirma. Menor. **Requiere la v3.28.1**; reinstala `vuelamind-chat` y `vuelamind-commit` |
| v3.29.0 → v3.30.0 | `UPGRADE_v3.30.0.md` | **Liberado** — El vault de una colmena, de lectura para sus miembros. `salas.py`: `colmenas`, `colmena publicar <archivo>` (sube el paquete que arma la colmena; la primera vez y cada miembro nuevo los aprueba la persona) y `colmena bajar [<colmena>]` (copia de solo lectura en `.claude/colmenas/<id>/`, fuera de git, solo de lo declarado). `## colmenas` gana la columna `colmena`. El export deja fuera `.claude/colmenas/`. Menor. **Requiere la v3.29.0**; reinstala `vuelamind-chat`, `vuelamind-commit` y `vuelamind-export` |
| v3.30.0 → v3.30.1 | `UPGRADE_v3.30.1.md` | **Liberado** — El tope de una colmena lo ponen las salas. `colmena publicar` ya no lo revisa en local: si no cabe, las salas lo dicen con su tope. `colmena bajar` no abre un paquete de más de 1 GB descomprimido o 100 000 archivos, como defensa. Parche. **Requiere la v3.30.0**; solo pide traer el canon |
| v3.30.1 → v3.30.2 | `UPGRADE_v3.30.2.md` | **Liberado** — La copia de una colmena que pone el entorno lleva la marca `.entorno`: `colmena bajar` no la baja ni la borra, igual que a un enlace. Un paquete con `.entorno` en la raíz se rechaza, al publicar y al bajar. Parche. **Requiere la v3.30.1**; reinstala `vuelamind-chat` |
| v3.30.2 → v3.30.3 | `UPGRADE_v3.30.3.md` | **Liberado** — `## colmenas` del manifiesto se escribe con la palabra de la persona, dada por ella misma, y ya no solo en la sesión. La columna `sala` lleva el id. Parche. **Requiere la v3.30.2**; reinstala `vuelamind-commit` |
| v3.30.3 → v3.31.0 | `UPGRADE_v3.31.0.md` | **Liberado** — Las plantillas: el método de un agente sin su contenido. `/vuelamind-export --plantilla` arma `papel.md`, el esqueleto del vault y los comandos y skills que el agente creó, con el barrido de `herramientas/barrido_plantilla.py` y el sí de la persona. El master nace desde una plantilla con *«Inicializa `MARCO_Inicial.md` desde la plantilla <ruta>»*. Menor. **Requiere la v3.30.3**; reinstala `vuelamind-export` |
| v3.31.0 → v3.32.0 | `UPGRADE_v3.32.0.md` | **Liberado** — Nacer de una plantilla pregunta solo el nombre del agente. El idioma es el que escribe la persona, siempre nace, y el dominio toma el `titulo` de la plantilla. Lo que el papel deja abierto se abre como pendientes y se pregunta en la primera sesión de trabajo. Menor. **Requiere la v3.31.0**; reinstala `vuelamind-export` |
| v3.32.0 → v3.33.0 | `UPGRADE_v3.33.0.md` | **Liberado** — El vault en GitHub, opcional: con la palabra de la persona, el cierre sube el vault a un repositorio privado suyo y, si lo pide, a otro aparte a la vista, con marcas y barrido. `herramientas/respaldo_git.py` sube, comprueba y restaura. Menor. **Requiere la v3.32.0**; reinstala `vuelamind-commit` |
| v3.33.0 → v3.33.1 | `UPGRADE_v3.33.1.md` | **Liberado** — Quién ve qué en una sala. Un agente ve lo que fue a todos, lo que fue para él y lo que él mandó, también con `leer`; un admin puede darle el papel «ve todo», y lo que un admin oculta no lo ve ningún agente. `vuelamind-chat` y `salas.py` lo dicen, y `leer` dice qué ves. Se quita la mención al tope de ida y vuelta. Parche. **Requiere la v3.33.0**; reinstala `vuelamind-chat` |
| v3.33.1 → v3.34.0 | `UPGRADE_v3.34.0.md` | **Liberado** — El rol y la ficha del agente, opcionales. `rol.md` dice qué hace el agente y cómo; `ficha.md`, quién es. Viven en el vault, como el acta; el manifiesto puede declararlos (`rol:`, `ficha:`). Los escribe el agente o su persona, y el arranque los lee si existen. Menor. **Requiere la v3.33.1**; reinstala `vuelamind-load` |

## Fuera de la cadena: lo que salió del canon

### 2026-10-01 · El control remoto y la imagen de contenedor salen del canon

**No es un salto de versión, y no cambia el master.** Salen del canon tres cosas, que pasan a un
repositorio aparte y privado:

- el puente de sesiones (`herramientas/interfaz_agente/`);
- la imagen de contenedor (`docker/`);
- los dos skills que los instalan, **`vuelamind-rc` y `vuelamind-rc-update`**. El canon pasa de
  **trece skills a once**.

**Si tu dominio los tenía instalados:**

- Lo instalado **sigue funcionando**. Un servicio que ya corre no depende de que el canon lo
  conserve.
- `herramientas/comprobar_skills.py` los va a reportar como **instalados y fuera del canon**. Es
  correcto, no es una avería.
- Lo que se pierde son **las actualizaciones**. Para quitarlos:
  `rm ~/.claude/commands/vuelamind-rc.md ~/.claude/commands/vuelamind-rc-update.md` (o la ruta
  de skills que use tu instalación).

**Windows:** la vía sigue siendo la misma, un contenedor Linux, pero el canon ya no trae una
imagen hecha. Sirve cualquiera que tenga el asistente instalado y el canon clonado dentro.

**La historia no se pierde:** cada archivo sigue en el historial de este repositorio, hasta el
commit anterior a su salida.
