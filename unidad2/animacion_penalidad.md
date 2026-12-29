# Animación. Método de penalidad

**Módulo 2.5.** Métodos de penalidad y de barrera  
**Apuntes.** Secciones 2.5.1 y 2.5.3; ejercicio 2.5.4  
**Láminas.** Unidad 2, secciones 2.5.1 y 2.5.3

El problema es

$$
\min\;(x_1-2)^2+(x_2-1)^2\qquad\text{sujeto a}\qquad g(x)=x_1+x_2-2\le0 .
$$

La penalidad cuadrática cobra por salir de la región factible. En cada iteración se minimiza

$$
\Phi_\rho(x)=f(x)+\rho\,\max\{g(x),0\}^2
$$

y luego se multiplica $\rho$ por un factor fijo.

El primer gráfico muestra las curvas de nivel de $\Phi_\rho$ y sus mínimos $x(\rho)$, en azul. La zona gris es la región factible, el círculo vacío es el mínimo libre de $f$ y el punto naranjo es la solución. El segundo gráfico es un corte de $\Phi_\rho$ a lo largo de la recta que une esos dos puntos.

```{raw} html
<div id="pen" class="animacion">
  <div class="controles">
    <label>ρ inicial <input name="p" type="range" min="0.2" max="5" step="0.2" value="0.4"><output></output></label>
    <label>Factor <input name="factor" type="range" min="2" max="10" value="3"><output></output></label>
  </div>
  <svg viewBox="-16 0 730 630" role="img" aria-label="Curvas de nivel de la función penalizada con sus mínimos y corte de la función sobre una recta">
    <clipPath id="pen-c1"><rect x="50" y="28" width="640" height="320"/></clipPath>
    <clipPath id="pen-c2"><rect x="50" y="430" width="640" height="150"/></clipPath>
    <g id="pen-fondo"></g>
    <g id="pen-datos"></g>
  </svg>
  <p id="pen-valores"></p>
  <p id="pen-mensaje" aria-live="polite"></p>
  <noscript>La animación necesita JavaScript.</noscript>
</div>
<script>
(() => {
  const { num, restriccion } = Animacion;
  restriccion("pen", {
    parametro: (rho0, factor, k) => rho0 * factor ** k,
    minimo: rho => 1 / (1 + 2 * rho),                                // g(x(ρ))
    termino: (s, rho) => rho * Math.max(s, 0) ** 2,
    textos: (k, rho, s) => [
      `ρ = ${num(rho[k])}, &nbsp; x(ρ) = (${num((3 + s[k]) / 2)}, ${num((1 + s[k]) / 2)}), &nbsp; g = ${num(s[k])}, &nbsp; μ ≈ 2ρg = ${num(2 * rho[k] * s[k])}.`,
      `Número de condición del Hessiano: ${num(1 + 2 * rho[k])}. Con tolerancia 0.001 para g, el método termina en k = ${s.findIndex(v => v < 1e-3)}.`],
  });
})();
</script>
```

## Preguntas

### Pregunta 1. Violación de la restricción

Avance hasta que $g(x(\rho))<0.01$. Obtenga después el valor exacto de $\rho$ desde el que se cumple e indique si algún $\rho$ finito entrega un punto factible.

<details>
<summary>Resultado para comprobar</summary>

En el mínimo, $g(x(\rho))=1/(1+2\rho)$. Es menor que 0.01 si $\rho>49.5$. Es positivo para todo $\rho$ finito, así que la solución se alcanza solo en el límite y siempre desde afuera.

</details>

### Pregunta 2. Factor de aumento

Con $\rho$ inicial igual a 1, compare los factores 2 y 10. Anote en qué iteración termina el método y el número de condición en esa iteración.

<details>
<summary>Resultado para comprobar</summary>

Con factor 2 termina en $k=9$, con $\rho=512$ y número de condición 1025. Con factor 10 termina en $k=3$, con $\rho=1000$ y número de condición 2001. El factor grande resuelve menos subproblemas, pero cada uno parte más lejos de su solución y tiene curvas de nivel más alargadas, en las que el descenso de gradiente avanza lento.

</details>

### Pregunta 3. Multiplicador

Observe el valor de $2\rho g$ al avanzar. Indique su límite y compruébelo con las condiciones KKT.

<details>
<summary>Resultado para comprobar</summary>

El valor es $2\rho/(1+2\rho)$ y tiende a 1. En $x^*=(1.5,\,0.5)$ se tiene $\nabla f=(-1,-1)$ y $\nabla g=(1,1)$. La condición $\nabla f+\mu\nabla g=0$ entrega $\mu^*=1$.

</details>
