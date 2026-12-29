# Animación. Descenso de gradiente con paso fijo

**Módulo 2.2.** Métodos de primer orden  
**Apuntes.** Secciones 2.2.1 y 2.2.5  
**Láminas.** Unidad 2, secciones 2.2.1 y 2.2.5

Para $f(x)=x_1^2+10x_2^2$ el gradiente es $\nabla f(x)=(2x_1,\,20x_2)$. Con un paso fijo $\alpha$, cada iteración multiplica las componentes por un factor constante:

$$
\begin{aligned}
x_1^{(k+1)}&=(1-2\alpha)\,x_1^{(k)},\\
x_2^{(k+1)}&=(1-20\alpha)\,x_2^{(k)}.
\end{aligned}
$$

Mueva los controles y arrastre el punto inicial, el más grande, sobre las curvas de nivel. El punto naranjo es el mínimo.

```{raw} html
<style>
#gd { font-family: var(--pst-font-family-heading); font-size: 0.85rem; margin: 1.5rem 0; }
#gd .controles { display: flex; flex-wrap: wrap; gap: 0.6rem 2rem; align-items: center; }
#gd label { display: flex; align-items: center; gap: 0.6rem; flex: 1 1 240px; margin: 0; }
#gd input { flex: 1; min-width: 0; accent-color: var(--pst-color-primary); }
#gd output { min-width: 3em; font-variant-numeric: tabular-nums; }
#gd button { font: inherit; width: 7.5em; padding: 0.3em 0; color: inherit; background: none; border: 1px solid currentColor; border-radius: 2px; }
#gd svg { display: block; width: 100%; margin: 0.8rem 0; overflow: hidden; }
#gd text { font-size: 15px; fill: currentColor; }
#gd .curva { fill: none; stroke: #a0a0a0; }
#gd .eje { fill: none; stroke: currentColor; }
#gd .linea { fill: none; stroke: var(--pst-color-primary); stroke-width: 1.8; }
#gd .iter { fill: var(--pst-color-primary); }
#gd .futuro { opacity: 0.3; }
#gd .minimo { fill: #d55e00; }
#gd-inicio { cursor: grab; touch-action: none; fill: currentColor; stroke: transparent; stroke-width: 26px; }
#gd p { margin: 0.2rem 0; font-variant-numeric: tabular-nums; }
@media (max-width: 575px) { #gd text { font-size: 24px; } }
</style>
<div id="gd">
  <div class="controles">
    <label>Paso α <input id="gd-a" type="range" min="0.001" max="0.11" step="0.001" value="0.09"><output id="gd-va"></output></label>
    <label>Iteración k <input id="gd-k" type="range" min="0" max="40" value="0"><output id="gd-vk"></output></label>
    <button id="gd-play" type="button">Reproducir</button>
  </div>
  <svg viewBox="-16 0 730 596" role="group" aria-label="Curvas de nivel con la trayectoria del método y valor de f por iteración">
    <clipPath id="gd-c1"><rect x="50" y="28" width="640" height="320"/></clipPath>
    <clipPath id="gd-c2"><rect x="50" y="420" width="650" height="126"/></clipPath>
    <g id="gd-fondo"></g>
    <g id="gd-datos"></g>
    <circle id="gd-inicio" r="6" tabindex="0" role="button" aria-label="Punto inicial. Se mueve con el ratón o con las flechas del teclado"/>
  </svg>
  <p id="gd-valores"></p>
  <p id="gd-mensaje" aria-live="polite"></p>
  <noscript>La animación necesita JavaScript.</noscript>
</div>
<script>
(() => {
  const $ = id => document.getElementById("gd-" + id), N = 40;
  const X = x => 370 + 80 * x, Y = y => 188 - 80 * y;              // plano (x₁, x₂)
  const K = k => 50 + 16 * k, F = f => 483 - 9 * Math.max(-9, Math.log10(f));  // f por iteración, escala logarítmica
  const num = v => v !== 0 && (Math.abs(v) < 1e-3 || Math.abs(v) >= 1e4)
    ? v.toExponential(2).replace(/e\+?(-?)(\d+)/, (_, s, n) => `·10<sup>${s ? "−" : ""}${n}</sup>`).replace(/^-/, "−")
    : v.toFixed(4).replace(/^-/, "−");
  const paso = ([x1, x2], a) => [x1 * (1 - 2 * a), x2 * (1 - 20 * a)];
  const f = ([x1, x2]) => x1 ** 2 + 10 * x2 ** 2;
  let inicio = [3, 1], reloj;

  $("fondo").innerHTML = `<g clip-path="url(#gd-c1)">` + [0.5, 2, 5, 10, 19, 32, 50].map(c =>
      `<ellipse class="curva" cx="${X(0)}" cy="${Y(0)}" rx="${80 * Math.sqrt(c)}" ry="${80 * Math.sqrt(c / 10)}"/>`).join("") + `</g>
    <path class="eje" d="M50 28V348H690 M50 420V546H690"/>` +
    [-4, -2, 0, 2, 4].map(x => `<text x="${X(x)}" y="374" text-anchor="middle">${x < 0 ? "−" + -x : x}</text>`).join("") +
    [-2, -1, 0, 1, 2].map(y => `<text x="42" y="${Y(y) + 5}" text-anchor="end">${y < 0 ? "−" + -y : y}</text>`).join("") +
    [0, 10, 20, 30, 40].map(k => `<text x="${K(k)}" y="566" text-anchor="middle">${k}</text>`).join("") +
    [["10⁶", 6], ["1", 0], ["10⁻⁶", -6]].map(([t, e]) => `<text x="42" y="${F(10 ** e) + 5}" text-anchor="end">${t}</text>`).join("") +
    `<text x="50" y="18">x₂</text><text x="690" y="396" text-anchor="end">x₁</text>
     <text x="50" y="412">f(x) en cada iteración (escala logarítmica)</text><text x="690" y="586" text-anchor="end">iteración k</text>`;

  const dibujar = () => {
    const a = +$("a").value, k = +$("k").value, xs = [inicio];
    for (let i = 0; i < N; i++) xs.push(paso(xs[i], a));
    const plano = xs.map(([x1, x2]) => [X(x1), Y(x2)]), valores = xs.map((x, i) => [K(i), F(f(x))]);
    const puntos = (p, clase) => p.map(([x, y]) => `<circle class="iter ${clase}" cx="${x}" cy="${y}" r="3"/>`).join("");
    $("datos").innerHTML = `<g clip-path="url(#gd-c1)">
        <polyline class="linea" points="${plano.slice(0, k + 1).join(" ")}"/>${puntos(plano.slice(0, k + 1), "")}
        <circle class="minimo" cx="${X(0)}" cy="${Y(0)}" r="5"/></g>
      <g clip-path="url(#gd-c2)">${puntos(valores.slice(k + 1), "futuro")}${puntos(valores.slice(0, k + 1), "")}</g>`;
    $("inicio").setAttribute("cx", plano[0][0]);
    $("inicio").setAttribute("cy", plano[0][1]);

    $("va").textContent = a.toFixed(3);
    $("vk").textContent = k;
    let n = 0;
    for (let x = inicio; Math.hypot(2 * x[0], 20 * x[1]) > 1e-3 && n < 5000; n++) x = paso(x, a);
    $("valores").innerHTML = `x<sup>(${k})</sup> = (${xs[k].map(num).join(", ")}), &nbsp; f = ${num(f(xs[k]))}. &nbsp;
      Factores: ${num(1 - 2 * a)} en x₁ y ${num(1 - 20 * a)} en x₂.`;
    const r = inicio[1] === 0 ? 0 : 1 - 20 * a;                    // sin componente x₂ no hay zigzag
    $("mensaje").textContent = r < -1 ? "Diverge: |x₂| crece en cada iteración."
      : r === -1 ? "No converge: x₂ alterna entre dos valores."
      : `Converge ${r < 0 ? "en zigzag: x₂ cambia de signo en cada iteración" : "sin zigzag"}. Llega a ‖∇f‖ ≤ 0.001 en ${n} iteraciones.`;
  };

  const mover = (x1, x2) => {                                      // múltiplos de 0.1 dentro del gráfico
    inicio = [[x1, 3.9], [x2, 1.9]].map(([v, m]) => Math.round(10 * Math.max(-m, Math.min(m, v))) / 10 + 0);
    dibujar();
  };
  const detener = () => { clearInterval(reloj); reloj = 0; $("play").textContent = "Reproducir"; };
  $("a").oninput = dibujar;
  $("k").oninput = () => { detener(); dibujar(); };
  $("play").onclick = () => {
    if (reloj) return detener();
    if (+$("k").value === N) $("k").value = 0;
    $("play").textContent = "Pausar";
    reloj = setInterval(() => { $("k").value++; dibujar(); if (+$("k").value === N) detener(); }, 300);
  };
  $("inicio").onpointerdown = e => $("inicio").setPointerCapture(e.pointerId);
  $("inicio").onpointermove = e => {
    if (!$("inicio").hasPointerCapture(e.pointerId)) return;
    const p = new DOMPoint(e.clientX, e.clientY).matrixTransform($("fondo").getScreenCTM().inverse());
    mover((p.x - 370) / 80, (188 - p.y) / 80);
  };
  $("inicio").onkeydown = e => {
    const d = { ArrowLeft: [-0.1, 0], ArrowRight: [0.1, 0], ArrowUp: [0, 0.1], ArrowDown: [0, -0.1] }[e.key];
    if (d) { e.preventDefault(); mover(inicio[0] + d[0], inicio[1] + d[1]); }
  };
  dibujar();
})();
</script>
```

## Preguntas

### Pregunta 1. Límite del paso

Parta de $(3,\,1)$ y aumente $\alpha$ desde 0.04 hasta 0.11. Indique en qué valores aparece el zigzag y en cuáles el método deja de converger. Justifique con los factores.

<details>
<summary>Resultado para comprobar</summary>

El factor de $x_2$ es $1-20\alpha$. Es negativo si $\alpha>0.05$ y produce zigzag. En $\alpha=0.1$ vale $-1$ y $x_2$ alterna entre dos valores. Si $\alpha>0.1$, su valor absoluto es mayor que 1 y el método diverge. Es la condición $0<\alpha<2/L$ con $L=20$.

</details>

### Pregunta 2. Paso más rápido

Busque, desde $(3,\,1)$, el paso que necesita menos iteraciones. Compárelo con $\alpha=2/(\mu+L)$, donde $\mu=2$ y $L=20$ son los valores propios del Hessiano.

<details>
<summary>Resultado para comprobar</summary>

El mínimo es 45 iteraciones, con $\alpha=0.088$ y $\alpha=0.089$. El paso $2/(\mu+L)\approx0.091$ necesita 51. Ese paso iguala el valor absoluto de los dos factores, cerca de 0.82, y minimiza el mayor de ellos. El criterio de término, en cambio, usa el gradiente $(2x_1,\,20x_2)$, donde $x_2$ pesa diez veces más, y favorece un paso algo menor que reduce $x_2$ más rápido.

</details>

### Pregunta 3. Un inicio especial

Elija $\alpha=0.105$ y ubique el punto inicial en $(3,\,0)$. Explique por qué el método converge aunque $\alpha>2/L$.

<details>
<summary>Resultado para comprobar</summary>

El punto está sobre un eje de las elipses y $x_2^{(k)}=0$ en todas las iteraciones, así que el factor $1-20\alpha=-1.1$ no actúa. Solo cuenta $1-2\alpha=0.79$. Basta mover el inicio a $x_2=0.1$ para que diverja: la condición $\alpha<2/L$ asegura la convergencia desde *cualquier* punto.

</details>
