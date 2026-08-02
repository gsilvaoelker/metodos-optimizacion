# Métodos de Optimización

**INGT1030 — Universidad Mayor · Semestre 2026-2**
Profesor: Gerardo Silva Oelker

Aquí están los ejemplos en Python del curso. Puedes **leerlos en este sitio** o
**abrirlos y ejecutarlos en Google Colab** con un clic, sin instalar nada.

No son demostraciones cerradas. Cada uno tiene una celda de parámetros hecha
para que la cambies, vuelvas a ejecutar y veas qué se mueve. Los métodos
numéricos se entienden así, no leyéndolos.

Si es tu primera vez, parte por [Cómo usar este sitio](como_usar).
Al terminar cada unidad, usa la [autoevaluación](autoevaluacion) para comprobar
que puedes distinguir evidencia numérica de una conclusión matemática.

## Unidad 1 — Fundamentos

| Semana | Capítulo | Qué vas a hacer |
|---|---|---|
| 3 | [Series de Taylor](unidad1/01_series_taylor) | Aproximar una función por polinomios y medir cuánto te puedes alejar antes de que la aproximación deje de servir |
| 4 | [Ecuaciones no lineales](unidad1/02_ecuaciones_no_lineales_tir) | Resolver $f(x)=0$ con bisección, Newton-Raphson y secante, y ver por qué uno necesita 6 iteraciones y otro 30. Aplicación: la TIR de un proyecto |
| 7 | [Condiciones de optimalidad](unidad1/03_condiciones_optimalidad) | Encontrar puntos candidatos a óptimo y decidir si son mínimo, máximo o punto de silla |

## Unidad 2 — Métodos de gradiente y restricciones

| Semana | Capítulo | Qué vas a hacer |
|---|---|---|
| 8 | [Convexidad](unidad2/01_convexidad) | Verificar por qué la convexidad convierte un mínimo local en global |
| 8–9 | [Descenso de gradiente con Armijo](unidad2/02_descenso_gradiente_armijo) | Programar el método de descenso más simple y descubrir dónde fracasa |
| 9 | [Gradiente conjugado](unidad2/03_gradiente_conjugado) | Arreglar ese fracaso con dos líneas de código y ganar un factor de 30 |
| 9 | [Localización de instalaciones](unidad2/04_aplicacion_localizacion_instalaciones) | Decidir dónde instalar un centro de distribución para seis tiendas |
| 11 | [Multiplicadores de Lagrange](unidad2/05_multiplicadores_lagrange) | Optimizar cuando el punto está obligado a estar sobre una curva |
| 11 | [Condiciones KKT](unidad2/06_condiciones_kkt) | Usar las KKT como test para descartar candidatos que no pueden ser óptimos |
| 11 | [Método de penalidad](unidad2/07_metodo_penalidad) | Convertir un problema con restricciones en una secuencia sin restricciones |
| 11 | [Método de punto interior](unidad2/08_metodo_punto_interior) | Lo mismo, pero sin salirte nunca de la región factible |
| — | [Entrenar un modelo de lenguaje](unidad2/09_aplicacion_modelo_lenguaje) 🔹 | Entrenar un LLM diminuto con el mismo Armijo de la semana 8 |

## Unidad 3 — Métodos de segundo orden

| Semana | Capítulo | Qué vas a hacer |
|---|---|---|
| 13 | [Newton multivariado](unidad3/01_newton_multivariado) | Usar la curvatura para resolver en 21 iteraciones lo que al gradiente le costaba 20000 |
| 13 | [BFGS](unidad3/02_bfgs) | Conseguir casi la velocidad de Newton sin calcular el Hessiano |
| 13 | [Minimización de costos](unidad3/03_aplicacion_minimizacion_costos) | Diseñar una línea de transmisión de 100 MW al mínimo costo |
| — | [Volatilidad implícita](unidad3/04_aplicacion_volatilidad_implicita) 🔹 | Deducir con Black-Scholes qué riesgo está cobrando el mercado |

## Unidad 4 — Optimización lineal

| Semana | Capítulo | Qué vas a hacer |
|---|---|---|
| 14 | [Método Simplex](unidad4/01_metodo_simplex) | Resolver un problema de mezcla de producción de forma exacta y finita |

🔹 **Material complementario**: no entra en las evaluaciones. Está aquí porque
conecta el curso con problemas que vas a encontrar fuera de él.

## Cómo se encadena todo

El curso tiene una sola línea argumental, y conviene tenerla a la vista.

**La Unidad 1 arma las herramientas.** Taylor entrega modelos locales lineales
y cuadráticos; varios métodos del curso los usan para construir direcciones o
pasos. Los métodos de raíces resuelven ecuaciones $F(x)=0$. Eso no es lo mismo
que optimizar, pero aparece al buscar puntos estacionarios mediante
$F(x)=\nabla f(x)$. Las condiciones de optimalidad permiten clasificar esos
candidatos; los criterios numéricos de parada solo indican cuándo detener el
algoritmo.

**La Unidad 2 construye el motor y choca con su límite.** El descenso de
gradiente funciona, pero en un valle mal condicionado se arrastra. El gradiente
conjugado lo mejora usando memoria de la dirección anterior. Después aparecen las
restricciones, y con ellas Lagrange, KKT, penalidad y barrera.

**La Unidad 3 resuelve el límite usando la segunda derivada.** Newton convierte
20000 iteraciones en 21, al precio de calcular e invertir el Hessiano. BFGS
consigue casi lo mismo estimándolo solo con gradientes, y por eso es el método
por defecto de casi todos los solvers que vas a usar en tu vida profesional.

**La Unidad 4 cambia las reglas.** En programación lineal, si existe un óptimo
finito y la región factible tiene puntos extremos, al menos un punto extremo es
óptimo. Simplex trabaja con aritmética finita y usa tolerancias en una
implementación numérica; además debe detectar infactibilidad, no acotamiento y
degeneración.
