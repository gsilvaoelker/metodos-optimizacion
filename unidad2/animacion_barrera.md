# Animación. Método de barrera

**Módulo 2.5.** Métodos de penalidad y de barrera  
**Apuntes.** Secciones 2.5.2 y 2.5.3; ejemplo 2.5.8  
**Láminas.** Unidad 2, secciones 2.5.2 y 2.5.3

El problema es el mismo de la [animación de penalidad](animacion_penalidad):

$$
\min\;(x_1-2)^2+(x_2-1)^2\qquad\text{sujeto a}\qquad g(x)=x_1+x_2-2\le0 .
$$

La barrera logarítmica encarece acercarse a la frontera desde adentro. En cada iteración se minimiza

$$
\Phi_\tau(x)=f(x)-\tau\ln\bigl(-g(x)\bigr),\qquad g(x)<0,
$$

y luego se divide $\tau$ por un factor fijo.

El primer gráfico muestra las curvas de nivel de $\Phi_\tau$ y sus mínimos $x(\tau)$, en azul. La zona gris es la región factible, el círculo vacío es el mínimo libre de $f$ y el punto naranjo es la solución. El segundo gráfico es un corte de $\Phi_\tau$ a lo largo de la recta que une esos dos puntos.

```{raw} html
<div id="bar" class="animacion">
  <div class="controles">
    <label>τ inicial <input name="p" type="range" min="0.2" max="4" step="0.2" value="2"><output></output></label>
    <label>Factor <input name="factor" type="range" min="2" max="10" value="3"><output></output></label>
  </div>
  <svg viewBox="-16 0 730 630" role="img" aria-label="Curvas de nivel de la función con barrera con sus mínimos y corte de la función sobre una recta">
    <clipPath id="bar-c1"><rect x="50" y="28" width="640" height="320"/></clipPath>
    <clipPath id="bar-c2"><rect x="50" y="430" width="640" height="150"/></clipPath>
    <g id="bar-fondo"></g>
    <g id="bar-datos"></g>
  </svg>
  <p id="bar-valores"></p>
  <p id="bar-mensaje" aria-live="polite"></p>
  <noscript>La animación necesita JavaScript.</noscript>
</div>
<script>
(() => {
  const { num, restriccion } = Animacion;
  restriccion("bar", {
    parametro: (tau0, factor, k) => tau0 / factor ** k,
    minimo: tau => -2 * tau / (1 + Math.sqrt(1 + 4 * tau)),           // g(x(τ))
    termino: (s, tau) => s < 0 ? -tau * Math.log(-s) : Infinity,
    textos: (k, tau, s) => [
      `τ = ${num(tau[k])}, &nbsp; x(τ) = (${num((3 + s[k]) / 2)}, ${num((1 + s[k]) / 2)}), &nbsp; g = ${num(s[k])}, &nbsp; μ ≈ τ/(−g) = ${num(-tau[k] / s[k])}.`,
      `Número de condición del Hessiano: ${num(1 + tau[k] / s[k] ** 2)}. Con tolerancia 0.001 para el cambio de x(τ), el método termina en k = ${
        s.findIndex((v, i) => i > 0 && Math.abs(v - s[i - 1]) / Math.SQRT2 < 1e-3)}.`],
  });
})();
</script>
```

## Preguntas

### Pregunta 1. Punto inicial

Indique si el método puede partir desde el mínimo libre $(2,\,1)$. Use el segundo gráfico para justificar.

<details>
<summary>Resultado para comprobar</summary>

No puede. En ese punto $g=1>0$ y $\ln(-1)$ no existe. La curva azul solo está definida para $g<0$. El punto inicial debe ser estrictamente factible, por ejemplo, $(0,\,0)$.

</details>

### Pregunta 2. Comparación con la penalidad

Anote $g$ para $\tau=1$ y compárelo con el de la penalidad para $\rho=1$. Obtenga después el valor de $\tau$ necesario para que $|g|<0.01$.

<details>
<summary>Resultado para comprobar</summary>

Con $\tau=1$, $g=-0.6180$. Con $\rho=1$, $g=0.3333$. La barrera llega desde el interior y la penalidad desde afuera. El mínimo de $\Phi_\tau$ cumple $g^2-g=\tau$. Al reemplazar $g=-0.01$ resulta $\tau=0.0101$, y cualquier valor menor sirve.

</details>

### Pregunta 3. Barrera con parámetro pequeño

Avance hasta las últimas iteraciones. Compare la curva azul con la gris y explique por qué no conviene comenzar con un $\tau$ muy pequeño.

<details>
<summary>Resultado para comprobar</summary>

En casi todo el interior $\Phi_\tau$ coincide con $f$, y el aumento se concentra en una franja muy delgada junto a la frontera. El número de condición es $1+\tau/g^2$. Cerca de la solución $g\approx-\tau$, así que crece como $1/\tau$. Un algoritmo que parte lejos no percibe la barrera hasta que está encima de ella. Por eso $\tau$ se reduce de a poco y cada subproblema comienza en la solución anterior.

</details>
