# Cómo usar este sitio

## Dos formas de usarlo

**Leer.** Navega los capítulos del menú de la izquierda. El texto, el código y
todos los resultados ya están calculados. No tienes que hacer nada más.

**Ejecutar.** Para cambiar los parámetros y ver qué pasa, abre el capítulo en
Google Colab. Corre en el navegador: **no instalas nada**.

Ambas cosas sirven, pero solo la segunda te enseña algo que no estaba escrito.

## Abrir un capítulo en Colab

Haz clic en la insignia
![Colab](https://colab.research.google.com/assets/colab-badge.svg)
del comienzo del capítulo, o en el ícono del cohete de la barra superior.

Necesitas una cuenta de Google (sirve la institucional). Colab abre **una copia
solo tuya**: rompe lo que quieras, no afectas al sitio ni a tus compañeros.

## Los cinco pasos

1. **Ejecuta todo primero.** `Entorno de ejecución → Ejecutar todas`, o
   `Ctrl+F9`. Deberías obtener resultados numéricamente consistentes con los
   que ves aquí; las últimas cifras pueden variar entre versiones de las bibliotecas.

2. **Ubica la celda de parámetros**, en la sección 2:

   ```python
   # ---- PARÁMETROS DEL ESTUDIANTE -----------------------------------------
   ORDEN_MAXIMO = 4
   # ------------------------------------------------------------------------
   ```

   Es la única que necesitas editar.

3. **Cambia un solo valor** y vuelve a ejecutar todo. Si mueves varios a la vez
   no vas a saber cuál causó qué. Es el error más común.

4. **Predice antes de ejecutar.** Anota qué esperas que pase. Cuando el
   resultado te contradice es cuando de verdad entiendes el método.

5. **Responde las preguntas de la sección 6.** Cada una tiene una respuesta que
   se ve en pantalla, no que se deduce en el aire.

6. **Cierra cada unidad con la [autoevaluación](autoevaluacion).** Predice antes
   de abrir las observaciones esperadas. Si solo reconoces la respuesta después
   de verla, todavía no dominas el criterio.

## Estructura de cada capítulo

Todos siguen el mismo orden, así sabes dónde buscar:

| Sección | Qué encuentras |
|---|---|
| Objetivo | Qué se resuelve y por qué importa en el curso |
| 1. Explicación matemática | Las fórmulas, lo mínimo necesario |
| 2. Parámetros modificables | **La celda que editas** |
| 3. Implementación | El código del método numérico |
| 4. Resultados numéricos | Tablas de valores y de convergencia |
| 5. Gráficos | Lo que acabas de calcular, dibujado |
| 6. Preguntas | Qué cambiar y qué observar |

## El módulo `metodos_unidad1.py`

Los algoritmos que se repiten (bisección, Newton-Raphson, secante,
clasificación de matrices) están en un archivo aparte en vez de copiados en cada
capítulo. La sección 3 te muestra su código completo de todos modos.

Esto te sirve para los talleres: puedes importar el módulo en tu propio notebook
y usar los métodos sin copiar y pegar. En Colab se descarga solo; no haces nada.

## Si algo sale mal

| Problema | Solución |
|---|---|
| Los números no calzan con el sitio | `Entorno de ejecución → Reiniciar y ejecutar todo` |
| Rompiste el notebook sin remedio | `Entorno de ejecución → Restablecer el entorno` y recarga la página |
| `NameError: name '...' is not defined` | Ejecutaste una celda sin las anteriores. Ejecuta todo desde arriba |
| Colab se desconectó | Normal si lo dejaste inactivo. Vuelve a ejecutar todo |

Tus cambios **no se guardan solos**. Para conservarlos:
`Archivo → Guardar una copia en Drive`.
