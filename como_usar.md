# Uso del sitio

## Lectura

Las páginas muestran el texto, las tablas y las figuras ya calculados. El código de las tablas y figuras está oculto: se abre con el botón «Mostrar código» de cada celda.

## Ejecución en Google Colab

Para modificar los datos y volver a calcular se usa Google Colab, que funciona en el navegador y no requiere instalar programas.

1. Abra el enlace «Abrir en Google Colab» al inicio del laboratorio. Se necesita una cuenta de Google.
2. Ejecute todo el laboratorio desde el menú *Entorno de ejecución*, con la opción *Ejecutar todas*.
3. Compare los resultados con los de este sitio. Las últimas cifras pueden variar según la versión de las bibliotecas.
4. Modifique los valores de la sección «Parámetros» y ejecute todo nuevamente.

Colab trabaja sobre una copia temporal, por lo que los cambios no afectan al original. Para conservarlos, use *Archivo* y luego *Guardar una copia en Drive*.

## Organización de los laboratorios

| Sección | Contenido |
|---|---|
| Objetivo | Problema que se resuelve y resultado esperado |
| Formulación | Modelo matemático y ecuaciones del método |
| Parámetros | Datos que se pueden modificar |
| Implementación | Código del método numérico |
| Resultados y figuras | Tablas, gráficos e interpretación |
| Ejercicios | Enunciado, datos y resultado para comprobar |

## Trabajo con los ejercicios

Los ejercicios parten del caso base, salvo que el enunciado indique otra cosa. Se recomienda el siguiente orden:

1. Estudie las secciones de los apuntes indicadas al inicio del laboratorio.
2. Resuelva a mano lo que pide el enunciado o escriba una predicción.
3. Modifique solo los parámetros indicados y ejecute el laboratorio completo.
4. Interprete la diferencia entre la predicción y el resultado.
5. Abra «Resultado para comprobar» al final.

Los ejercicios se citan con el número del laboratorio, por ejemplo, «ejercicio 2 del laboratorio 2.4.1». Los números con tres niveles, como «ejercicio 2.4.3», corresponden a los apuntes y a las láminas.

## Código de los métodos

Los algoritmos están en un archivo por unidad. Colab los descarga automáticamente al ejecutar la primera celda.

| Archivo | Métodos |
|---|---|
| `metodos_unidad1.py` | Bisección, Newton–Raphson, secante y clasificación de matrices |
| `metodos_unidad2.py` | Búsqueda de Armijo, descenso de gradiente, gradiente conjugado y subproblemas de penalidad y barrera |
| `metodos_unidad3.py` | Newton amortiguado, BFGS y Newton con paso completo |
| `metodos_unidad4.py` | Simplex en forma de tablas |

## Problemas frecuentes

| Situación | Solución |
|---|---|
| Los números no coinciden con los del sitio | *Entorno de ejecución*, *Reiniciar sesión y ejecutar todo* |
| Aparece `NameError` | Falta ejecutar una celda anterior. Ejecute todo el laboratorio |
| Se modificó el código y no se puede recuperar | Cierre la pestaña y abra nuevamente el enlace desde el sitio |
| Colab se desconectó por inactividad | Ejecute todo el laboratorio nuevamente |

## Declaración de uso de inteligencia artificial

Este sitio tiene fines exclusivamente educativos. Los textos, los ejercicios, el código, las figuras y el diseño se elaboraron con la asistencia de Claude Code, de Anthropic, a partir de los apuntes y las láminas del curso. Los resultados de los ejercicios se comprobaron numéricamente. El profesor del curso es responsable del contenido; si encuentra un error, comuníqueselo directamente.
