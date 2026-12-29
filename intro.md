# Métodos de Optimización

INGT1030, Escuela de Ingeniería, Universidad Mayor\
Primer semestre 2027\
Profesor: Gerardo Silva Oelker

Este sitio reúne los laboratorios computacionales del curso. Cada laboratorio resuelve en Python un problema tratado en los apuntes y en las láminas, permite modificar sus datos y termina con ejercicios que incluyen un resultado para comprobar.

La numeración de unidades, módulos, secciones, ejemplos y laboratorios es la misma en los apuntes, en las láminas y en este sitio. Al inicio de cada laboratorio se indican las secciones que conviene estudiar antes.

- [Uso del sitio](como_usar): lectura, ejecución en Google Colab y problemas frecuentes.
- [Autoevaluación](autoevaluacion): controles breves por unidad, con su resolución.

## Unidad 1. Fundamentos matemáticos

| Laboratorio | Contenido | Secciones | Ejemplos y ejercicios de los apuntes |
|---|---|---|---|
| [1.2.1 Series de Taylor](unidad1/01_series_taylor) | Aproximación de una función por polinomios y medición del error | 1.2.4, 1.2.5 | 1.2.10, 1.2.11 |
| [Animación. Método de Newton–Raphson](unidad1/animacion_newton_raphson) | Tangentes, convergencia cuadrática y casos en que el método falla | 1.3.2 | 1.3.3 |
| [1.3.1 Cálculo numérico de la TIR](unidad1/02_ecuaciones_no_lineales_tir) | Bisección, Newton–Raphson y secante en la evaluación de un proyecto | 1.3.1 a 1.3.6 | 1.3.6 |
| [1.4.1 Condiciones FONC, SONC y SOSC](unidad1/03_condiciones_optimalidad) | Cálculo y clasificación de puntos estacionarios | 1.4.5 a 1.4.7 | 1.4.8, 1.4.9, 1.4.10 |

El módulo 1.1, Álgebra lineal, no tiene laboratorio propio.

## Unidad 2. Métodos de primer orden y optimización con restricciones

| Laboratorio | Contenido | Secciones | Ejemplos y ejercicios de los apuntes |
|---|---|---|---|
| [2.1.1 Convexidad de conjuntos y funciones](unidad2/01_convexidad) | Comprobación numérica de la definición y sus límites | 2.1.5, 2.1.6 | 2.1.8, 2.1.9 |
| [Animación. Descenso de gradiente con paso fijo](unidad2/animacion_descenso_gradiente) | Efecto del paso y del punto inicial en la trayectoria | 2.2.1, 2.2.5 | |
| [2.2.1 Descenso de gradiente con Armijo](unidad2/02_descenso_gradiente_armijo) | Trayectoria y convergencia en la función de Rosenbrock | 2.1.3, 2.2.1, 2.2.2, 2.2.7 | 2.2.4, 2.2.6, 2.2.7, 2.2.9 |
| [2.2.2 Gradiente conjugado de Fletcher–Reeves](unidad2/03_gradiente_conjugado) | Comparación con el descenso de gradiente | 2.2.4, 2.2.5, 2.2.7 | 2.2.11, 2.2.13, 2.2.14 |
| [2.2.3 Localización de instalaciones](unidad2/04_aplicacion_localizacion_instalaciones) | Ubicación de un centro de distribución para seis tiendas | 2.2.6, 2.2.7 | 2.2.15 |
| [2.3.1 Multiplicadores de Lagrange](unidad2/05_multiplicadores_lagrange) | Solución simbólica y sensibilidad del valor óptimo | 2.3.3, 2.3.4 | 2.3.2 |
| [2.4.1 Condiciones KKT](unidad2/06_condiciones_kkt) | Evaluación de las cuatro condiciones en puntos dados | 2.4.2, 2.4.3 | 2.4.2, 2.4.3 |
| [Animación. Método de penalidad](unidad2/animacion_penalidad) | Llegada a la solución desde la región infactible | 2.5.1, 2.5.3 | 2.5.4 |
| [2.5.1 Penalidad cuadrática](unidad2/07_metodo_penalidad) | Error y condicionamiento según el parámetro de penalidad | 2.5.1, 2.5.3, 2.5.5 | 2.5.4 |
| [Animación. Método de barrera](unidad2/animacion_barrera) | Llegada a la solución desde el interior | 2.5.2, 2.5.3 | 2.5.8 |
| [2.5.2 Punto interior](unidad2/08_metodo_punto_interior) | Barrera inversa y barrera logarítmica | 2.5.2, 2.5.3, 2.5.5 | 2.5.6, 2.5.7 |
| [Complementario. Entrenamiento de un modelo de lenguaje](unidad2/09_aplicacion_modelo_lenguaje) | Descenso de gradiente aplicado a la predicción de palabras | 2.2.7 | |

## Unidad 3. Métodos de segundo orden

| Laboratorio | Contenido | Secciones | Ejemplos y ejercicios de los apuntes |
|---|---|---|---|
| [3.1.1 Newton multivariado](unidad3/01_newton_multivariado) | Método amortiguado y convergencia cuadrática | 3.1.2, 3.1.5 | 3.1.4, 3.1.5, 3.1.6 |
| [3.1.2 BFGS](unidad3/02_bfgs) | Aproximación de la inversa del Hessiano con gradientes | 3.1.3 a 3.1.5 | 3.1.7 |
| [3.2.1 Costo de una línea de transmisión](unidad3/03_aplicacion_minimizacion_costos) | Conductancia y voltaje de costo mínimo | 3.2.1, 3.2.3 | 3.2.1 |
| [3.2.2 Volatilidad implícita de una opción](unidad3/04_aplicacion_volatilidad_implicita) (complementario) | Calibración del modelo de Black–Scholes | 3.2.2, 3.2.3 | 3.2.2 |

## Unidad 4. Optimización lineal

| Laboratorio | Contenido | Secciones | Ejemplos y ejercicios de los apuntes |
|---|---|---|---|
| [Animación. Programación lineal y método Simplex](unidad4/animacion_programacion_lineal) | Vértices, tabla de cada pivote y precios sombra | 4.1.3, 4.1.5 | 4.1.2, 4.1.3 |
| [4.1.1 Método Simplex](unidad4/01_metodo_simplex) | Mezcla de producción, holguras y precios sombra | 4.1.2 a 4.1.6 | 4.1.1 a 4.1.4 |

Los laboratorios complementarios no entran en las evaluaciones.
