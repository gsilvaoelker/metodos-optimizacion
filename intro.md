# Métodos de Optimización

**INGT1030 — Universidad Mayor · Semestre 2026-2**
Profesor: Gerardo Silva Oelker

Aquí están los ejemplos en Python del curso. Puedes **leerlos en este sitio** o
**abrirlos y ejecutarlos en Google Colab** con un clic, sin instalar nada.

No son demostraciones cerradas. Cada uno tiene una celda de parámetros hecha
para que la cambies, vuelvas a ejecutar y veas qué se mueve. Los métodos
numéricos se entienden así, no leyéndolos.

Si es tu primera vez, parte por [Cómo usar este sitio](como_usar).

## Unidad 1 — Fundamentos

| Semana | Capítulo | Qué vas a hacer |
|---|---|---|
| 3 | [Series de Taylor](unidad1/01_series_taylor) | Aproximar una función por polinomios y medir cuánto te puedes alejar antes de que la aproximación deje de servir |
| 4 | [Ecuaciones no lineales](unidad1/02_ecuaciones_no_lineales_tir) | Resolver $f(x)=0$ con bisección, Newton-Raphson y secante, y ver por qué uno necesita 6 iteraciones y otro 30. Aplicación: la TIR de un proyecto |
| 7 | [Condiciones de optimalidad](unidad1/03_condiciones_optimalidad) | Encontrar puntos candidatos a óptimo y decidir si son mínimo, máximo o punto de silla |

Las unidades 2, 3 y 4 se irán publicando durante el semestre.

## Por qué esta unidad importa

La Unidad 1 no es un preámbulo: es la maquinaria con la que funciona todo lo
que viene después.

**Taylor** te da el modelo local. Ningún método sabe cómo es la función
completa; solo puede mirar el punto donde está parado y aproximarla por un
polinomio. Todos los métodos de descenso del curso minimizan, en cada
iteración, una aproximación de Taylor.

**Los métodos de raíces** resuelven $f(x) = 0$. Como la condición de
optimalidad es $\nabla f(x^*) = 0$, buscar un óptimo *es* resolver un sistema
de ecuaciones no lineales. Cambia el nombre, no el problema.

**Las condiciones de optimalidad** te dicen cuándo parar, y si el punto al que
llegaste es realmente un mínimo o solo un lugar donde el gradiente se anuló.
