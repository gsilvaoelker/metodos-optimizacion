# Animación. Método de Newton–Raphson

**Módulo 1.3.** Solución de ecuaciones no lineales  
**Apuntes.** Sección 1.3.2; ejemplo 1.3.3  
**Láminas.** Unidad 1, sección 1.3.2

Newton–Raphson reemplaza la función por su recta tangente en $x_i$. El cruce de la tangente con el eje $x$ es la aproximación siguiente:

$$
x_{i+1}=x_i-\frac{f(x_i)}{f'(x_i)}.
$$

Elija la función y el punto inicial $x_0$, que se marca en el eje con el punto más grande. Avance con las flechas para dibujar una tangente por iteración. El punto naranjo es la raíz.

```{raw} html
<div id="nr" class="animacion">
  <div class="controles">
    <label>Función <select name="f" id="nr-f"><option value="0">e⁻ˣ − x</option><option value="1">x³ − 2x + 2</option></select></label>
    <label>Inicio x₀ <input name="x0" id="nr-x0" type="range" min="-1" max="3" step="0.01" value="3"><output></output></label>
  </div>
  <svg viewBox="-16 0 730 640" role="img" aria-label="Gráfico de la función con las tangentes del método y valor absoluto de f por iteración">
    <clipPath id="nr-c1"><rect x="50" y="28" width="640" height="320"/></clipPath>
    <g id="nr-datos"></g>
  </svg>
  <p id="nr-valores"></p>
  <p id="nr-mensaje" aria-live="polite"></p>
  <noscript>La animación necesita JavaScript.</noscript>
</div>
<script>
(() => {
  const $ = id => document.getElementById("nr-" + id), N = 20, { num, ejes } = Animacion;
  const casos = [
    { f: x => Math.exp(-x) - x, df: x => -Math.exp(-x) - 1, x: [-1.2, 3.2], y: [-4, 4], x0: [-1, 3, 3], raiz: 0.5671432904,
      mx: [-1, 0, 1, 2, 3], my: [-4, -2, 0, 2, 4] },
    { f: x => x ** 3 - 2 * x + 2, df: x => 3 * x ** 2 - 2, x: [-2.6, 2.6], y: [-9, 13], x0: [-2.5, 2.5, 0], raiz: -1.7692923542,
      mx: [-2, -1, 0, 1, 2], my: [-8, -4, 0, 4, 8, 12] },
  ];
  const K = i => 50 + 32 * i, E = f => 590 - 7 * (16 + Math.max(-16, Math.log10(Math.abs(f))));  // |f| en escala logarítmica
  const dec = x => x.toFixed(6).replace("-", "−");

  $("f").oninput = () => {
    [$("x0").min, $("x0").max, $("x0").value] = casos[$("f").value].x0;
    $("k").value = 0;
  };

  Animacion.iniciar("nr", "Iteración i", N, 1000, valor => {
    const c = casos[valor("f")], k = valor("k"), xs = [valor("x0")];
    for (let i = 0; i < 100; i++) xs.push(xs[i] - c.f(xs[i]) / c.df(xs[i]));
    const X = x => 50 + 640 * (x - c.x[0]) / (c.x[1] - c.x[0]), Y = y => 348 - 320 * (y - c.y[0]) / (c.y[1] - c.y[0]);
    const curva = [...Array(161).keys()].map(j => c.x[0] + (c.x[1] - c.x[0]) * j / 160).map(x => [X(x), Y(c.f(x))]);
    const puntos = (is, y, clase) => is.map(i => `<circle class="iter ${clase}" cx="${K(i)}" cy="${y(i)}" r="3"/>`).join("");
    const is = [...Array(N + 1).keys()], fs = i => E(c.f(xs[i]));
    $("datos").innerHTML = ejes(50, 28, 690, 348, c.mx.map(x => [X(x), x]), c.my.map(y => [Y(y), y]), "x", "f(x)") +
      ejes(50, 436, 690, 590, [0, 5, 10, 15, 20].map(i => [K(i), i]), [["1", 1], ["10⁻⁸", 1e-8], ["10⁻¹⁶", 1e-16]].map(([t, v]) => [E(v), t]),
        "iteración i", "|f(xᵢ)| en cada iteración (escala logarítmica)") +
      `<g clip-path="url(#nr-c1)"><path class="eje" d="M50 ${Y(0)}H690"/><polyline class="eje" stroke-width="1.8" points="${curva.join(" ")}"/>` +
      xs.slice(0, k + 1).map((x, i) => `<g class="${i < k - 1 ? "tenue" : ""}"><path class="guia" d="M${X(x)} ${Y(0)}V${Y(c.f(x))}"/>` +
        (i < k ? `<path class="linea" d="M${X(x)} ${Y(c.f(x))}L${X(xs[i + 1])} ${Y(0)}"/>` : "") +
        `<circle class="iter" cx="${X(x)}" cy="${Y(c.f(x))}" r="3"/></g>`).join("") +
      `<circle class="minimo" cx="${X(c.raiz)}" cy="${Y(0)}" r="5"/>` +
      xs.slice(0, k + 1).map((x, i) => `<circle class="${i ? "iter" : "inicio"}" cx="${X(x)}" cy="${Y(0)}" r="${i ? 3.5 : 6}"/>`).join("") + `</g>` +
      puntos(is.slice(k + 1), fs, "tenue") + puntos(is.slice(0, k + 1), fs, "");

    const n = xs.findIndex(x => Math.abs(c.f(x)) <= 1e-10), fuera = xs[k] < c.x[0] || xs[k] > c.x[1];
    $("valores").innerHTML = `x<sub>${k}</sub> = ${dec(xs[k])}, &nbsp; f(x<sub>${k}</sub>) = ${num(c.f(xs[k]))}, &nbsp;
      f′(x<sub>${k}</sub>) = ${num(c.df(xs[k]))}.${fuera ? " El punto está fuera del gráfico." : ""}`;
    $("mensaje").textContent = n >= 0 ? `Converge: |f(xᵢ)| ≤ 10⁻¹⁰ en ${n} iteraciones.`
      : Math.abs(xs[100] - xs[98]) < 1e-6 ? "No converge: las iteraciones terminan alternando entre 0 y 1."
      : "No converge en 100 iteraciones.";
  });
})();
</script>
```

## Preguntas

### Pregunta 1. Convergencia cuadrática

Elija $f(x)=e^{-x}-x$ y $x_0=0$, como en el ejemplo 1.3.3. Avance de a una iteración, anote $|f(x_i)|$ y describa cómo cambia el exponente.

<details>
<summary>Resultado para comprobar</summary>

Los valores son 1, 0.1065, $1.3\times10^{-3}$, $2.0\times10^{-7}$ y $4.4\times10^{-15}$. El exponente se duplica, aproximadamente, en cada iteración. Con cuatro iteraciones basta para $|f(x_i)|\le10^{-10}$.

</details>

### Pregunta 2. Un ciclo

Elija $f(x)=x^3-2x+2$ y $x_0=0$. Calcule a mano $x_1$ y $x_2$ y explique lo que muestra la animación. Pruebe después con $x_0=0.1$.

<details>
<summary>Resultado para comprobar</summary>

Como $f(0)=2$ y $f'(0)=-2$, se obtiene $x_1=1$. Como $f(1)=1$ y $f'(1)=1$, se obtiene $x_2=0$. El método vuelve al inicio y se repite. Desde $x_0=0.1$ las iteraciones se acercan al mismo ciclo: 1.0142, 0.0797, 1.0091, y así sucesivamente. Un punto inicial cercano no evita el problema.

</details>

### Pregunta 3. Tangente casi horizontal

Con la misma función, use $x_0=0.82$ y haga una iteración. Explique el resultado con el valor de $f'(x_0)$.

<details>
<summary>Resultado para comprobar</summary>

La derivada es $f'(0.82)=0.0172$ y $f(0.82)=0.9114$. El paso es $-0.9114/0.0172\approx-53$ y $x_1\approx-52.17$ queda fuera del gráfico. El método se recupera y converge, pero necesita 14 iteraciones. Desde $x_0=-2$ bastan 4.

</details>
