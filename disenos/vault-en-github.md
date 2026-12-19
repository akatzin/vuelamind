# El vault en GitHub: respaldo y, si se quiere, a la vista

**Estado: diseño decidido, sin construir.** Opcional: un dominio sin la clave `git` no cambia en nada.

## Qué es

Al cerrar, el vault se sube a un repositorio de GitHub de la persona. Hay dos modos, y cada uno
tiene su propio repositorio:

| Modo | El repositorio | Qué sube | Antes de cada subida |
|---|---|---|---|
| `respaldo` | privado, y solo lo lee su dueño | el vault entero, menos lo que nunca sale | que siga privado y sin otros lectores; si no, no sube |
| `a-la-vista` | público, o compartido con quien la persona diga | el vault entero, menos lo que nunca sale y lo marcado | el barrido; con un hallazgo, no sube |

**El mecanismo del entorno sigue siendo la fuente.** GitHub es una copia de un solo sentido: el
cierre sube y nada baja solo al vault.

## Por qué sí es respaldo

El master dice hoy que el método no replica ni respalda nada, y la lección 49 dice que un
replicador no es deshacer. Esto es otra cosa: **cada cierre es un commit, nunca se fuerza un push
y la historia no se reescribe**. Por eso una escritura equivocada no pisa la copia buena, que es
justo lo que la lección 49 le pide a un respaldo.

**Una historia que nadie lee no se mantiene.** El 2026-08-28 una casa borró la historia git de
su vault porque ningún instrumento la consultaba. Ésta tiene dos lectores fijos:

- **`comprobar`** clona el respaldo en una carpeta temporal y compara cada archivo con el vault.
  Corre en el cierre, una vez por semana.
- **`restaurar`** trae el respaldo a una carpeta vacía; desde ahí se sigue como con
  `/vuelamind-join`. Nunca escribe sobre un vault con contenido.

## Cómo

- **Manifiesto:** `git: <cuenta>/<repo> · respaldo`, y una segunda línea para
  `<cuenta>/<repo> · a-la-vista`.
- **En `/vuelamind-commit`:** un paso después del paso 4, con el validador en verde y antes de
  soltar el candado. Corre `herramientas/respaldo_git.py`.
- **El vault no se vuelve un repositorio.** No se le crea `.git`, para no chocar con la
  sincronización del entorno. Cada subida:
  1. trae solo la punta remota (`fetch --depth 1`) a un repositorio temporal, fuera del vault;
  2. arma el árbol con los archivos del vault;
  3. hace el commit con esa punta como padre;
  4. empuja sin forzar.

  Si el árbol no cambió, no hay commit. Es el mecanismo de `vmp-hive` 0.6.0, generalizado.
- **Lo que nunca sale:**
  - `.cierre.lock/` y los enlaces simbólicos;
  - lo que el export trata como credencial (llaves, `.env`, `*.pem`, archivos `600`/`400`);
  - los archivos de más de 50 MB, que se nombran en el reporte.
- **La llave:**
  - debe ser un token fine-grained del dueño, solo para ese repositorio (Contents: write,
    Metadata: read);
  - la guarda la persona en su terminal: llavero `vuelamind-git`, cuenta `<cuenta>/<repo>`, o un
    archivo `600`;
  - llega a git por un ayudante de credenciales que lee una variable; nunca va en la línea de
    órdenes.
- **El commit:** el mensaje es `cierre <AAAA-MM-DD> · <instancia>`, y el autor es el nombre del
  asistente.
- **Si no sube, el cierre no se cae.** El reporte dice en una línea por qué no subió, y el
  vault sigue bien.
- **Varias máquinas:** cada una sube su árbol sobre la punta remota. Gana el último árbol y la
  historia guarda los dos.

## A la vista

Lo que el Bloque D lista no sale nunca, tampoco aquí.

1. **Solo con la palabra de la persona, dada en el chat.** Se anota en `Decisiones.md` con su
   fecha.
2. **Siempre en un repositorio aparte, que empieza desde el estado de ese día.** Pasar el
   respaldo a público expondría su historia entera, no solo lo de hoy.
3. **Sube el vault entero menos lo marcado.** Se marca de dos formas:
   - una nota, con `a-la-vista: no` en su frontmatter;
   - una carpeta, con un archivo `.no-a-la-vista` dentro; vale para todo lo que contiene.

   Lo nuevo sale si nadie lo marca, así que la regla que sigue es la red.
4. **El barrido en cada subida.** Corre `barrido_plantilla.py` sobre lo que va a subir, con
   el inventario del Bloque D como `--extra`. Cada hallazgo se enseña con archivo y renglón, y no
   sube nada hasta que la persona lo resuelve.
5. **Antes de la primera subida se dice en llano:** *«lo que suba aquí queda en la historia, y
   quitarlo después no lo borra de quien ya lo vio»*.

## La entrevista no crece

No es una pregunta nueva. La nota del final («dónde vive esto») suma una línea: *«Si quieres,
puede respaldarse también en un repositorio tuyo de GitHub; se activa cuando me lo pidas.»* Se
activa con *«respalda el vault en GitHub»*. La persona crea el repositorio y guarda la llave en
su terminal. El asistente comprueba el repositorio, escribe la clave en el manifiesto y hace la
primera subida y su `comprobar`.

## Decidido (Akatzin, 2026-12-18)

1. `a-la-vista` sube el vault entero menos lo marcado.
2. `a-la-vista` va siempre en un repositorio aparte del respaldo.
3. Si no sube, el cierre termina con `vuelamind:cierre-ok` y una línea de aviso; el cierre
   siguiente lo vuelve a intentar.
4. La herramienta va en el canon. `vmp-hive` deja su copia y usa la del canon.
