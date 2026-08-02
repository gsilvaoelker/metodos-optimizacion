# Autoevaluación por unidad

Esto no reemplaza una evaluación formal. Sirve para detectar si puedes
**predecir, ejecutar e interpretar** un método sin confundir un iterado con una
solución validada.

Para cada control:

1. escribe tu predicción antes de ejecutar;
2. registra el criterio numérico usado;
3. compara con la observación esperada solo al final.

## Unidad 1 — Modelos locales y ecuaciones no lineales

**Control.** En el notebook de TIR usa `f(r) = r` con intervalo `(-1.0, 1.0)`.
¿Qué debe devolver la primera iteración de bisección? Luego reduce
`MAX_ITERACIONES` hasta forzar un fallo en el caso financiero.

:::{dropdown} Observación esperada
El punto medio es exactamente `0.0`; el algoritmo debe terminar en la primera
iteración. Cuando el presupuesto no alcanza, debe aparecer un `RuntimeError`:
devolver el último punto como si fuera una raíz sería incorrecto.
:::

**Criterio de dominio.** Explica por qué $\nabla f(x)=0$ puede plantearse como
un problema de raíces, pero resolver $F(x)=0$ no equivale en general a
minimizar.

:::{dropdown} Pista
Una raíz de $\nabla f$ solo es un punto estacionario. Puede ser mínimo, máximo
o silla; se necesitan convexidad o condiciones de segundo orden para
clasificarlo.
:::

## Unidad 2 — Descenso, convexidad y restricciones

**Control.** En Armijo cambia `RHO` y `C1`, ejecuta todo y verifica que la
trayectoria cambie. Después prueba una dirección $d$ con
$\nabla f(x)^\top d\geq0$ directamente en `busqueda_armijo`.

:::{dropdown} Observación esperada
Los parámetros deben llegar realmente al algoritmo. Una dirección que no es de
descenso debe producir `ValueError`; reducir indefinidamente el paso no corrige
una dirección ascendente.
:::

**Control.** En convexidad encuentra una función no convexa cuya cuerda elegida
no presente una brecha negativa en la malla.

:::{dropdown} Observación esperada
No detectar una violación con una cuerda y una malla finita no demuestra
convexidad. Una sola brecha negativa sí la refuta. Para demostrarla se necesita
un argumento global, por ejemplo justificar $f''(x)\geq0$ en todo el intervalo.
:::

## Unidad 3 — Newton y BFGS

**Control.** Evalúa Newton multivariado en un punto donde el Hessiano tenga un
autovalor negativo. Comprueba tanto $\nabla f(x)^\top d<0$ como
$f(x_{k+1})<f(x_k)$.

:::{dropdown} Observación esperada
La dirección de Newton pura puede no ser de descenso. La implementación usa
$-\nabla f$ como respaldo y Armijo solo acepta un paso que produzca descenso
suficiente.
:::

**Control de dominio.** En el problema de costos usa un punto inicial con
conductancia o voltaje no positivo.

:::{dropdown} Observación esperada
El algoritmo debe rechazarlo. La función contiene $1/(ce^2)$ y el modelo físico
exige $c>0$ y $e>0$; una salida numérica fuera de ese dominio no es un diseño.
:::

## Unidad 4 — Programación lineal

**Control.** Ejecuta `simplex_tabular` con
$c=(1,1)$, $A=(1,-1)$ y $b=(1)$. Luego cambia el lado derecho a un valor
negativo.

:::{dropdown} Observación esperada
El primer problema es no acotado y debe producir `ValueError`. El segundo queda
fuera del alcance de esta implementación, que arranca con el origen factible y
por eso requiere $b\geq0$; necesitaría fase I.
:::

**Criterio de cierre.** Indica por qué una implementación de Simplex en punto
flotante sí usa tolerancias, aunque el algoritmo algebraico tenga terminación
finita bajo reglas anti-ciclado.

:::{dropdown} Pista
Los costos reducidos, razones y pivotes se representan con error de redondeo.
Compararlos con cero exacto puede provocar decisiones espurias.
:::
