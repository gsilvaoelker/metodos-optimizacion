// Código común de las animaciones interactivas (páginas unidad*/animacion_*.md).
const Animacion = {
  // Cuatro decimales, o potencia de 10 si el número es muy grande o muy pequeño.
  num: v => v !== 0 && (Math.abs(v) < 1e-3 || Math.abs(v) >= 1e4)
    ? v.toExponential(2).replace(/e\+?(-?)(\d+)/, (_, s, n) => `·10<sup>${s ? "−" : ""}${n}</sup>`).replace(/^-/, "−")
    : v.toFixed(4).replace(/^-/, "−"),

  // Ejes de un gráfico con bordes en píxeles. Cada marca es [posición, texto].
  ejes: (izq, arriba, der, abajo, marcasX, marcasY, nombreX, nombreY) =>
    `<path class="eje" d="M${izq} ${arriba}V${abajo}H${der}"/>` +
    marcasX.map(([x, t]) => `<text x="${x}" y="${abajo + 26}" text-anchor="middle">${String(t).replace("-", "−")}</text>`).join("") +
    marcasY.map(([y, t]) => `<text x="${izq - 8}" y="${y + 5}" text-anchor="end">${String(t).replace("-", "−")}</text>`).join("") +
    `<text x="${izq}" y="${arriba - 10}">${nombreY}</text><text x="${der}" y="${abajo + 48}" text-anchor="end">${nombreX}</text>`,

  // Agrega el control de la iteración y llama a dibujar(valor) ante cada cambio, donde valor(nombre) lee un control.
  iniciar(id, nombre, maximo, ms, dibujar) {
    const raiz = document.getElementById(id);
    raiz.querySelector(".controles").insertAdjacentHTML("beforeend", `<div class="iteracion"><label for="${id}-k">${nombre}</label>
      <button type="button" aria-label="Retroceder una iteración">←</button>
      <input id="${id}-k" name="k" type="range" min="0" max="${maximo}" value="0">
      <button type="button" aria-label="Avanzar una iteración">→</button><output></output></div>
      <button type="button" class="reproducir">Reproducir</button>`);
    const k = raiz.querySelector("[name=k]"), [atras, adelante, play] = raiz.querySelectorAll("button");
    let reloj;
    const detener = () => { clearInterval(reloj); reloj = 0; play.textContent = "Reproducir"; };
    const actualizar = () => {
      dibujar(n => +raiz.querySelector(`[name=${n}]`).value);
      raiz.querySelectorAll("input").forEach(e =>
        e.parentElement.querySelector("output").textContent = (+e.value).toFixed((e.step.split(".")[1] || "").length).replace("-", "−"));
      atras.disabled = +k.value === 0;
      adelante.disabled = k.value === k.max;
    };
    const ir = v => { k.value = v; actualizar(); };
    raiz.oninput = e => { if (e.target === k) detener(); actualizar(); };
    atras.onclick = () => { detener(); ir(+k.value - 1); };
    adelante.onclick = () => { detener(); ir(+k.value + 1); };
    play.onclick = () => {
      if (reloj) return detener();
      if (k.value === k.max) ir(0);
      play.textContent = "Pausar";
      reloj = setInterval(() => { ir(+k.value + 1); if (k.value === k.max) detener(); }, ms);
    };
    actualizar();
    return actualizar;
  },

  // Penalidad y barrera para min (x₁−2)² + (x₂−1)² s.a. g(x) = x₁ + x₂ − 2 ≤ 0.
  // Con s = g(x) y t = x₁ − x₂ − 1 queda f = ((1−s)² + t²)/2, y el mínimo de Φ = f + termino(s, p) está en t = 0.
  restriccion(id, { parametro, minimo, termino, textos }) {
    const $ = n => document.getElementById(`${id}-${n}`), N = 12;
    const X = x => 130 + 160 * x, Y = y => 268 - 160 * y;              // plano (x₁, x₂)
    const S = s => 450 + 200 * s, V = v => 580 - 50 * v;               // corte de Φ en t = 0
    const punto = (s, t) => [X((s + t + 3) / 2), Y((s - t + 1) / 2)];
    const curva = (clase, phi) => `<polyline class="${clase}" points="${
      [...Array(321).keys()].map(i => i / 100 - 2).concat(-0.005, -1e-3, -1e-4, -1e-6).sort((a, b) => a - b)
        .filter(s => phi(s) < 1e6).map(s => [S(s), V(phi(s))]).join(" ")}"/>`;
    const f = s => (1 - s) ** 2 / 2;

    $("fondo").innerHTML = `<path class="region" d="M${[[-0.5, -0.5], [2.5, -0.5], [0.5, 1.5], [-0.5, 1.5]].map(([x, y]) => [X(x), Y(y)]).join("L")}Z"/>
      <rect class="region" x="50" y="430" width="${S(0) - 50}" height="150"/>
      <path class="eje" d="M${X(0.5)} 28L${X(2.5)} 348M${S(0)} 430V580"/>` +
      Animacion.ejes(50, 28, 690, 348, [0, 1, 2, 3].map(x => [X(x), x]), [0, 1].map(y => [Y(y), y]), "x₁", "x₂") +
      Animacion.ejes(50, 430, 690, 580, [-2, -1, 0, 1].map(s => [S(s), s]), [0, 1, 2, 3].map(v => [V(v), v]),
        "g(x)", "Φ en la recta x₂ = x₁ − 1 (en gris, f)");

    Animacion.iniciar(id, "Iteración k", N, 700, valor => {
      const k = valor("k"), ps = [...Array(N + 1).keys()].map(i => parametro(valor("p"), valor("factor"), i));
      const ss = ps.map(minimo), p = ps[k], s = ss[k], phi = u => f(u) + termino(u, p);
      const extremo = (lejos, c) => {                                  // bisección para phi = c
        let a = s, b = lejos;
        for (let i = 0; i < 50; i++) { const m = (a + b) / 2; if (phi(m) < c) a = m; else b = m; }
        return a;
      };
      const nivel = c => {
        const a = extremo(s - 5, c), b = extremo(s + 5, c);
        return `<polygon class="curva" points="${[...Array(120).keys()].map(i => {
          const u = (a + b) / 2 + (b - a) / 2 * Math.cos(Math.PI * i / 60);
          return punto(u, (i < 60 ? 1 : -1) * Math.sqrt(Math.max(0, 2 * (c - phi(u)))));
        }).join(" ")}"/>`;
      };
      const circulo = ([x, y], clase, r) => `<circle class="${clase}" cx="${x}" cy="${y}" r="${r}"/>`;
      const plano = ss.slice(0, k + 1).map(u => punto(u, 0));
      $("datos").innerHTML = `<g clip-path="url(#${id}-c1)">
          ${[0.02, 0.1, 0.25, 0.5, 0.9, 1.5, 2.3, 3.5].map(d => nivel(phi(s) + d)).join("")}
          ${circulo(punto(1, 0), "libre", 5)}${circulo(punto(0, 0), "minimo", 5)}
          <polyline class="linea" points="${plano.join(" ")}"/>${plano.map(q => circulo(q, "iter", 3.5)).join("")}</g>
        <g clip-path="url(#${id}-c2)">${curva("curva", f)}${curva("linea", phi)}</g>
        ${circulo([S(0), V(0.5)], "minimo", 5)}${circulo([S(s), V(phi(s))], "iter", 4.5)}`;
      [$("valores").innerHTML, $("mensaje").innerHTML] = textos(k, ps, ss);
    });
  },
};
