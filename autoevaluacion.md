# Autoevaluación

Cada control se resuelve a mano en pocos minutos. El código permite comprobar el resultado en el laboratorio indicado, abierto en Google Colab. La respuesta aparece al desplegar la última línea.

## Unidad 1. Fundamentos matemáticos

### Control 1.1. Error de una aproximación de Taylor

Sección 1.2.4 y laboratorio 1.2.1.

Aproxime $e^{0.5}$ con el polinomio de Taylor de orden 2 de $e^x$ en torno a cero. Calcule el error y compárelo con la cota del resto de Lagrange en el intervalo $[0,\,0.5]$.

<details>
<summary>Respuesta</summary>

$T_2(0.5)=1+0.5+0.125=1.6250$ y $e^{0.5}=1.6487$. El error es 0.0237. La cota es $\dfrac{e^{0.5}}{3!}(0.5)^3=0.0343$, mayor que el error.

</details>

### Control 1.2. Bisección con raíz en el punto medio

Módulo 1.3 y laboratorio 1.3.1.

Aplique la bisección a $f(x)=x^3$ en el intervalo $[-1,\,1]$ e indique el resultado de la primera iteración. Compruébelo al final del laboratorio:

```python
raiz, historial = m1.biseccion(lambda x: x**3, -1.0, 1.0)
print(raiz, historial)
```

<details>
<summary>Respuesta</summary>

Los extremos tienen signos opuestos y el punto medio es $0$, donde $f(0)=0$. El método termina en la primera iteración con la raíz exacta.

</details>

### Control 1.3. Puntos estacionarios

Módulo 1.4 y laboratorio 1.4.1.

Encuentre y clasifique los puntos estacionarios de $f(x)=x_1^3-3x_1+x_2^2$. Explique por qué resolver $\nabla f(x)=0$ no equivale a minimizar $f$.

<details>
<summary>Respuesta</summary>

$\nabla f(x)=(3x_1^2-3,\;2x_2)$ se anula en $(1,0)$ y $(-1,0)$. El Hessiano es diagonal, con elementos $6x_1$ y $2$. En $(1,0)$ es definido positivo y el punto es un mínimo local. En $(-1,0)$ es indefinido y el punto es un punto silla. Además, $f$ no tiene mínimo global, porque disminuye sin límite cuando $x_1\to-\infty$. La ecuación $\nabla f(x)=0$ solo entrega candidatos.

</details>

## Unidad 2. Métodos de primer orden y optimización con restricciones

### Control 2.1. Alcance de una comprobación numérica

Sección 2.1.5 y laboratorio 2.1.1.

Para $f(x)=x^3$, compare la función con la cuerda que une los puntos de abscisa $0$ y $1$, y después con la que une los puntos de abscisa $-1$ y $0$. Indique qué se concluye en cada caso sobre la convexidad de $f$ en $[-1,\,1]$.

<details>
<summary>Respuesta</summary>

Ambas cuerdas están sobre la recta $y=x$. En $[0,1]$ se cumple $x^3\le x$ y no hay contradicción con la convexidad, pero una sola cuerda no la demuestra. En $[-1,0]$ se cumple $x^3\ge x$, por ejemplo $-0.125>-0.5$ en $x=-0.5$. Basta esa cuerda para concluir que $f$ no es convexa en $[-1,1]$.

</details>

### Control 2.2. Condición de Armijo

Sección 2.1.3 y laboratorio 2.2.1.

Considere $f(x)=x_1^2+x_2^2$ y el punto $x=(1,0)$. Determine si $d=(1,0)$ y $d=(-1,0)$ son direcciones de descenso. Para la segunda, verifique si $\alpha=1$ cumple la condición de Armijo con $\beta=10^{-4}$.

```python
x = np.array([1.0, 0.0])
f_ej, g_ej = lambda x: x @ x, 2 * x
print(m2.busqueda_armijo(f_ej, x, np.array([-1.0, 0.0]), f_ej(x), g_ej))
```

<details>
<summary>Respuesta</summary>

$\nabla f(x)=(2,0)$. Con $d=(1,0)$, $\nabla f(x)^\top d=2>0$: es una dirección de ascenso, y el programa la rechaza con un error `ValueError`. Con $d=(-1,0)$, $\nabla f(x)^\top d=-2<0$. El paso $\alpha=1$ lleva al origen, donde $f=0\le1-2\times10^{-4}$, y se acepta.

</details>

### Control 2.3. Condiciones KKT

Sección 2.4.2 y laboratorio 2.4.1.

Considere $\min\,x_1^2+x_2^2$ sujeto a $1-x_1\le0$. Evalúe las condiciones KKT en $(1,0)$ y en $(2,0)$.

<details>
<summary>Respuesta</summary>

En $(1,0)$ la restricción está activa. La estacionariedad exige $2-\mu=0$, de donde $\mu=2\ge0$, y se cumplen las cuatro condiciones. En $(2,0)$ la restricción está inactiva, por lo que $\mu=0$ y la estacionariedad exigiría $(4,0)=(0,0)$. No se cumple.

</details>

### Control 2.4. Penalidad y barrera

Módulo 2.5 y laboratorios 2.5.1 y 2.5.2.

Para $\min\,x^2$ sujeto a $1-x\le0$, calcule el mínimo de la función con penalidad cuadrática, $\rho=9$, y el de la función con barrera logarítmica, $\tau=0.1$. Indique cuál de los dos puntos es factible.

<details>
<summary>Respuesta</summary>

Con penalidad, $\Phi_\rho(x)=x^2+\rho\max\{1-x,0\}^2$ y $x(\rho)=\dfrac{\rho}{1+\rho}=0.9$, que es infactible. Con barrera, $\Phi_\tau(x)=x^2-\tau\ln(x-1)$ y $x(\tau)=\dfrac{1+\sqrt{1+2\tau}}{2}=1.0477$, que es factible. La solución es $x^*=1$.

</details>

## Unidad 3. Métodos de segundo orden

### Control 3.1. Dirección de Newton con Hessiano indefinido

Sección 3.1.2 y laboratorio 3.1.1.

Considere $f(x)=x_1^4-x_1^2+x_2^2$ y el punto $x=(0.1,\,0)$. Calcule la dirección de Newton y determine si es de descenso. Indique qué dirección usa el método amortiguado.

<details>
<summary>Respuesta</summary>

$\nabla f(x)=(-0.196,\,0)$ y el Hessiano es diagonal, con elementos $-1.88$ y $2$. La dirección de Newton es $d=(-0.1043,\,0)$ y $\nabla f(x)^\top d=0.0204>0$: es de ascenso y lleva hacia el punto silla $(0,0)$. El método amortiguado usa $-\nabla f(x)=(0.196,\,0)$, que apunta hacia el mínimo $(0.7071,\,0)$.

</details>

### Control 3.2. Dominio del modelo de costos

Sección 3.2.1 y laboratorio 3.2.1.

En el modelo $f(c,e)=500\,e+2\times10^6\,c+\dfrac{5\times10^{14}}{c\,e^2}$, evalúe el costo en $c=-1$ S y $e=10^4$ V. Explique por qué el algoritmo debe comprobar que cada punto cumpla $c>0$ y $e>0$.

<details>
<summary>Respuesta</summary>

$f=5\times10^6-2\times10^6-5\times10^6=-2\times10^6$ dólares. La fórmula entrega un número, pero una conductancia negativa no tiene significado físico. Fuera del dominio el costo puede ser negativo y disminuir sin límite, por lo que un método sin esa comprobación podría entregar un resultado sin sentido.

</details>

## Unidad 4. Optimización lineal

### Control 4.1. Problema no acotado

Sección 4.1.5 y laboratorio 4.1.1.

Considere $\max\,x_1+x_2$ sujeto a $x_1-x_2\le1$, $x_1,x_2\ge0$. Determine si tiene solución óptima. Después agregue la restricción $x_2\le3$ y resuélvalo.

```python
print(m4.simplex_tabular([1, 1], [[1, -1], [0, 1]], [1, 3], verboso=False)[:2])
```

<details>
<summary>Respuesta</summary>

El primer problema no es acotado: los puntos $(0,x_2)$ son factibles para todo $x_2\ge0$ y $Z=x_2$ crece sin límite. En la tabla, la columna de $x_2$ no tiene coeficientes positivos. Con $x_2\le3$, la solución es $(4,3)$ y $Z=7$.

</details>

### Control 4.2. Base inicial

Sección 4.1.5 y laboratorio 4.1.1.

En el problema anterior, reemplace la primera restricción por $x_1-x_2\le-1$. Explique por qué la función `simplex_tabular` no puede comenzar.

<details>
<summary>Respuesta</summary>

En el origen, la holgura sería $s_1=-1<0$ y la base inicial no es factible. El programa exige $b\ge0$. Este caso requiere el método de dos fases, que primero busca una base factible.

</details>

### Control 4.3. Tolerancia numérica

Sección 4.1.5 y laboratorio 4.1.1.

Simplex termina en un número finito de pasos si se evitan los ciclos. Explique por qué el programa compara los costos reducidos con $-10^{-10}$ y no con cero.

<details>
<summary>Respuesta</summary>

Los números se representan con precisión finita. Por ejemplo, en Python `0.1 + 0.2 - 0.3` entrega $5.6\times10^{-17}$ en lugar de cero. Un costo reducido que debería ser cero puede quedar con un valor negativo muy pequeño, y sin tolerancia el programa haría un pivote innecesario.

</details>
