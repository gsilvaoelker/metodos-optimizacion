# Animación. Programación lineal y método Simplex

**Módulo 4.1.** Programación lineal y método Simplex  
**Apuntes.** Secciones 4.1.3 y 4.1.5; ejemplos 4.1.2 y 4.1.3  
**Láminas.** Unidad 4, secciones 4.1.3 y 4.1.5

Es el caso guía del módulo, con dos datos que se pueden modificar: la utilidad $c_1$ del primer producto y las horas de máquina $b_1$. En el caso original, $c_1=40$ y $b_1=40$.

$$
\begin{aligned}
\max\quad&Z=c_1x_1+30x_2\\
\text{sujeto a}\quad&2x_1+x_2\le b_1&&\text{(máquina)}\\
&x_1+2x_2\le50&&\text{(mano de obra)}\\
&x_1,\,x_2\ge0 .
\end{aligned}
$$

Avance con las flechas para hacer un pivote a la vez. La línea azul recorre los vértices que visita Simplex y la línea segmentada es la recta de nivel de $Z$ en el vértice actual. La flecha es la dirección de $c$, en la que $Z$ aumenta. El punto naranjo es el óptimo. En la tabla, el pivote se destaca en naranjo.

```{raw} html
<style>
#pl .tabla { overflow-x: auto; }
#pl table { margin: 0.8rem 0; font-variant-numeric: tabular-nums; }
#pl th, #pl td { text-align: right; min-width: 3.6em; }
#pl th:first-child, #pl td:first-child { text-align: left; }
#pl tr:last-child td { border-top: 1px solid var(--pst-color-text-muted); }
#pl .pivote { color: #d55e00; font-weight: 600; }
#pl .nivel { stroke-dasharray: 7 4; }
#pl .recorrido { stroke-width: 3.5; }
@media (max-width: 575px) { #pl table { width: 100%; } #pl th, #pl td { min-width: 0; padding-right: 0.2rem; } }
</style>
<div id="pl" class="animacion">
  <div class="controles">
    <label>Utilidad c₁ <input name="c1" type="range" min="0" max="80" value="40"><output></output></label>
    <label>Máquina b₁ <input name="b1" type="range" min="10" max="110" value="40"><output></output></label>
  </div>
  <svg viewBox="-16 0 730 402" role="img" aria-label="Región factible, recorrido de Simplex y recta de nivel de Z">
    <clipPath id="pl-c1"><rect x="50" y="28" width="640" height="320"/></clipPath>
    <marker id="pl-punta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker>
    <g id="pl-fondo"></g>
    <g id="pl-datos"></g>
  </svg>
  <p id="pl-valores"></p>
  <p id="pl-mensaje" aria-live="polite"></p>
  <div class="tabla" id="pl-tabla"></div>
  <noscript>La animación necesita JavaScript.</noscript>
</div>
<script>
(() => {
  const $ = id => document.getElementById("pl-" + id), variables = ["x₁", "x₂", "s₁", "s₂"];
  const X = x => 50 + 11.6 * x, Y = y => 348 - 11.6 * y;              // igual escala en ambos ejes
  const frac = v => {                                                  // entero o fracción, como en los apuntes
    const d = [1, 2, 3, 6].find(d => Math.abs(v * d - Math.round(v * d)) < 1e-9);
    return String(Math.round(v * d) + 0).replace("-", "−") + (d > 1 ? "/" + d : "");
  };
  const dec = v => +v.toFixed(2);

  const simplex = (c1, b1) => {                                        // una tabla por vértice visitado
    const T = [[2, 1, 1, 0, b1], [1, 2, 0, 1, 50], [-c1, -30, 0, 0, 0]], base = [2, 3], tablas = [];
    for (;;) {
      const z = T[2].slice(0, 4), entra = z.indexOf(Math.min(...z)), optimo = z[entra] > -1e-9;
      const razon = [0, 1].map(i => !optimo && T[i][entra] > 1e-9 ? T[i][4] / T[i][entra] : Infinity), fila = razon[1] < razon[0] ? 1 : 0;
      const x = [0, 1].map(j => base.includes(j) ? T[base.indexOf(j)][4] : 0);
      tablas.push({ T: T.map(f => [...f]), base: [...base], entra, fila, razon, optimo, x });
      if (optimo) return tablas;
      const p = T[fila][entra];
      T[fila] = T[fila].map(v => v / p);
      T.forEach((f, i) => { if (i !== fila) T[i] = f.map((v, j) => v - f[entra] * T[fila][j]); });
      base[fila] = entra;
    }
  };

  $("fondo").innerHTML = Animacion.ejes(50, 28, 690, 348, [0, 10, 20, 30, 40, 50].map(x => [X(x), x]), [0, 10, 20].map(y => [Y(y), y]), "x₁", "x₂");

  Animacion.iniciar("pl", "Pivote", 2, 1500, valor => {
    const c1 = valor("c1"), b1 = valor("b1"), tablas = simplex(c1, b1);
    $("k").max = tablas.length - 1;
    const { T, base, entra, fila, razon, optimo, x } = tablas[valor("k")], final = tablas.at(-1).x;
    const Z = p => c1 * p[0] + 30 * p[1], z = Z(x), punto = p => [X(p[0]), Y(p[1])], par = p => `(${p.map(dec).join(", ")})`;
    const vertices = [[0, 0], [Math.min(b1 / 2, 50), 0], ...(b1 > 25 && b1 < 100 ? [[(2 * b1 - 50) / 3, (100 - b1) / 3]] : []), [0, Math.min(b1, 25)]];
    const largo = 6 / Math.hypot(c1, 30), y = Math.min(26, b1 - 2), xm = b1 < 75 ? 35 : 12;   // y, xm: rótulos sin cruces
    $("datos").innerHTML = `<g clip-path="url(#pl-c1)"><polygon class="region" points="${vertices.map(punto).join(" ")}"/>
        <path class="eje" d="M${punto([0, b1])}L${punto([b1 / 2, 0])}M${punto([0, 25])}L${punto([50, 0])}"/>
        <path class="linea nivel" d="M${punto([0, z / 30])}L${punto([60, (z - 60 * c1) / 30])}"/>
        <polyline class="linea recorrido" points="${tablas.slice(0, valor("k") + 1).map(t => punto(t.x)).join(" ")}"/></g>
      <text x="${X((b1 - y) / 2) + 12}" y="${Y(y) + 5}">máquina</text><text x="${X(xm)}" y="${Y(26.1 - xm / 2)}">mano de obra</text>
      <path class="eje" marker-end="url(#pl-punta)" d="M${punto(x)}L${punto([x[0] + largo * c1, x[1] + largo * 30])}"/>
      <circle class="iter" cx="${X(x[0])}" cy="${Y(x[1])}" r="7"/><circle class="minimo" cx="${X(final[0])}" cy="${Y(final[1])}" r="5"/>`;

    $("valores").textContent = `Vértice (x₁, x₂) = ${par(x)}, con Z = ${dec(z)}. Horas sin usar: ${dec(b1 - 2 * x[0] - x[1])} de máquina y ${dec(50 - x[0] - 2 * x[1])} de mano de obra.`;
    const optimos = vertices.filter(p => Math.abs(Z(p) - z) < 1e-9);
    $("mensaje").textContent = !optimo
      ? `Entra ${variables[entra]}, con el coeficiente más negativo de la fila Z, y sale ${variables[base[fila]]}, con la menor razón.`
      : `Óptimo: la fila Z no tiene coeficientes negativos. Precios sombra: ${frac(T[2][2])} por hora de máquina y ${frac(T[2][3])} por hora de mano de obra.` +
        (T[0][4] < 1e-9 || T[1][4] < 1e-9 ? " El vértice es degenerado: hay otros precios sombra posibles." : "") +
        (optimos.length > 1 ? ` Hay infinitas soluciones: todo el lado entre ${optimos.map(par).join(" y ")}.` : "");
    $("tabla").innerHTML = `<table><thead><tr>${["Base", ...variables, "LD", "Razón"].map(t => `<th>${t}</th>`).join("")}</tr></thead><tbody>${
      T.map((f, i) => `<tr><td>${i < 2 ? variables[base[i]] : "Z"}</td>${f.map((v, j) =>
        `<td class="${!optimo && i === fila && j === entra ? "pivote" : ""}">${frac(v)}</td>`).join("")}<td>${
        i === 2 || optimo ? "" : razon[i] < Infinity ? frac(razon[i]) : "—"}</td></tr>`).join("")}</tbody></table>`;
  });
})();
</script>
```

## Preguntas

### Pregunta 1. Cambio en la utilidad

Con $b_1=40$, mueva $c_1$ e indique para qué valores es óptimo cada vértice. Explique lo que ocurre en los valores límite.

<details>
<summary>Resultado para comprobar</summary>

El óptimo es $(0,25)$ si $c_1<15$, $(10,20)$ si $15<c_1<60$ y $(20,0)$ si $c_1>60$. En $c_1=15$ la recta de nivel es paralela a la restricción de mano de obra, y en $c_1=60$, a la de máquina. En esos dos casos todo un lado es óptimo.

</details>

### Pregunta 2. Precio sombra

Con $c_1=40$, aumente $b_1$ de 40 a 41 y compare el cambio de $Z$ con el precio sombra de la hora de máquina. Busque entre qué valores de $b_1$ se mantiene ese precio.

<details>
<summary>Resultado para comprobar</summary>

$Z$ pasa de 1000 a 1016.67. El aumento es el precio sombra, $50/3\approx16.67$. Se mantiene para $25<b_1<100$. Con menos de 25 horas, la mano de obra sobra y el precio sube a 30. Con más de 100 sobran horas de máquina y el precio es cero.

</details>

### Pregunta 3. Recorrido de Simplex

Con $b_1=40$, compare los vértices que visita el método con $c_1=40$ y con $c_1=20$.

<details>
<summary>Resultado para comprobar</summary>

Con $c_1=40$ entra primero $x_1$ y el recorrido es $(0,0)$, $(20,0)$, $(10,20)$. Con $c_1=20$ el coeficiente más negativo es $-30$, entra primero $x_2$ y el recorrido es $(0,0)$, $(0,25)$, $(10,20)$. En ambos casos el óptimo se alcanza en dos pivotes.

</details>
