# Cómo usar este sitio

## Leer o ejecutar

Tienes dos modos de trabajo, y ambos parten desde esta misma página.

**Leer.** Navega por los capítulos del menú de la izquierda. Ves el texto, el
código y todos los resultados y gráficos ya calculados. No necesitas hacer nada
más.

**Ejecutar.** Para modificar los parámetros y experimentar, abre el notebook en
Google Colab. Es un entorno de Python que corre en el navegador: **no tienes que
instalar Python ni ninguna librería**.

## Abrir un notebook en Google Colab

Dos caminos, ambos válidos:

- Haz clic en la insignia ![Colab](https://colab.research.google.com/assets/colab-badge.svg)
  que aparece al comienzo de cada capítulo.
- O usa el ícono del cohete <i class="fas fa-rocket"></i> en la barra superior
  derecha y elige **Colab**.

Necesitas una cuenta de Google (sirve la institucional). Colab abrirá una copia
del notebook que es **solo tuya**: los cambios que hagas no afectan al sitio ni
a los demás.

## Trabajar dentro de Colab

1. **Ejecuta todo primero.** Menú `Entorno de ejecución → Ejecutar todas`, o
   `Ctrl+F9`. Deberías reproducir exactamente los mismos números que ves en el
   sitio. Si no es así, avisa.
2. **Busca la celda de parámetros.** Está siempre en la sección 2, marcada así:

   ```python
   # ---- PARÁMETROS DEL ESTUDIANTE -----------------------------------------
   ORDEN_MAXIMO = 4
   # ------------------------------------------------------------------------
   ```

3. **Cambia un valor a la vez** y vuelve a ejecutar todas las celdas. Cambiar
   varios de golpe hace imposible saber cuál causó qué.
4. **Responde las preguntas de la sección 6.** Están pensadas para que el cambio
   de parámetro tenga una consecuencia observable y explicable.

Si rompes algo sin remedio: `Entorno de ejecución → Restablecer el entorno de
ejecución` y vuelve a cargar la página. Recuperas el notebook original.

## Estructura de cada capítulo

Todos siguen el mismo orden, para que sepas dónde buscar:

| Sección | Contenido |
|---|---|
| Título y objetivo | Qué se resuelve y por qué importa en el curso |
| 1. Explicación matemática | Las fórmulas, con el mínimo de teoría necesario |
| 2. Parámetros modificables | **La única celda que necesitas editar** |
| 3. Implementación del algoritmo | El código del método numérico |
| 4. Resultados numéricos | Tablas de valores y de convergencia |
| 5. Gráficos | Visualización de lo que acaba de calcularse |
| 6. Preguntas para experimentar | Qué cambiar y qué observar |

## El módulo `metodos_unidad1.py`

Los algoritmos reutilizables (bisección, Newton-Raphson, secante, clasificación
de matrices) están en un archivo aparte, `metodos_unidad1.py`, en vez de estar
copiados en cada notebook. Los notebooks lo importan y muestran su código fuente
en la sección 3, así que igual puedes leerlo completo.

Esto te sirve para los talleres: puedes importar el módulo en tu propio notebook
y usar los métodos sin copiar y pegar.

En Colab, la primera celda de código descarga el módulo automáticamente. No
tienes que hacer nada.

## Si prefieres trabajar en tu computador

Es opcional: todo funciona en Colab. Pero si quieres el repositorio completo,
las instrucciones están en el
[README del repositorio](https://github.com/gsilvaoelker/metodos-optimizacion#readme).
