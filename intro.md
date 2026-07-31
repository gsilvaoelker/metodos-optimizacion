# Métodos de Optimización

**INGT1030 — Universidad Mayor · Semestre 2026-2**
Profesor: Gerardo Silva Oelker

Este sitio reúne los ejemplos en Python del curso. Cada capítulo es un notebook
que puedes **leer aquí mismo** o **abrir y ejecutar en Google Colab** con un
clic, sin instalar nada en tu computador.

Los notebooks no son demostraciones cerradas: cada uno tiene una celda de
parámetros pensada para que la modifiques, vuelvas a ejecutar y veas qué cambia.

## Contenido disponible

### Unidad 1 — Fundamentos

| Semana | Capítulo | Tema |
|---|---|---|
| 3 | [Series de Taylor](unidad1/01_series_taylor) | Aproximación polinomial de una función y error de truncamiento |
| 4 | [Ecuaciones no lineales](unidad1/02_ecuaciones_no_lineales_tir) | Bisección, Newton-Raphson y secante. Aplicación: Tasa Interna de Retorno |
| 7 | [Condiciones de optimalidad](unidad1/03_condiciones_optimalidad) | FONC, SONC y SOSC. Matrices definidas positivas y diagonal dominantes |

Las unidades 2, 3 y 4 se irán publicando durante el semestre.

## Cómo se conecta con el curso

La Unidad 1 construye las tres herramientas que sostienen todo lo que viene
después:

- **Taylor** entrega el modelo local que aproxima una función complicada por un
  polinomio simple. Todos los métodos de descenso del curso minimizan, en cada
  iteración, una aproximación de Taylor.
- **Los métodos de raíces** resuelven $f(x) = 0$. Como la condición necesaria de
  optimalidad es $\nabla f(x^*) = 0$, buscar un óptimo *es* resolver un sistema
  de ecuaciones no lineales.
- **Las condiciones de optimalidad** dicen cuándo detenerse y cómo saber si el
  punto encontrado es un mínimo, un máximo o un punto de silla.

Si tienes dudas sobre cómo usar los notebooks, parte por
[Cómo usar este sitio](como_usar).
