"""Correcciones deterministas sobre el HTML generado por Jupyter Book 1.x."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path


ALT_BY_PAGE = {
    "unidad1/01_series_taylor.html": "Función original y aproximaciones de Taylor de distintos órdenes.",
    "unidad1/02_ecuaciones_no_lineales_tir.html": "VPN y comparación de convergencia de bisección, Newton y secante.",
    "unidad1/03_condiciones_optimalidad.html": "Curvas de nivel, superficie y ejes principales del Hessiano.",
    "unidad2/01_convexidad.html": "Curva, cuerda elegida y brecha de convexidad muestreada.",
    "unidad2/02_descenso_gradiente_armijo.html": "Trayectoria de Armijo en Rosenbrock y normas de convergencia.",
    "unidad2/03_gradiente_conjugado.html": "Trayectorias y convergencia de descenso y gradiente conjugado.",
    "unidad2/04_aplicacion_localizacion_instalaciones.html": "Mapa de costos, tiendas y trayectoria hacia la localización calculada.",
    "unidad2/05_multiplicadores_lagrange.html": "Restricción, curvas de nivel y candidato estacionario de Lagrange.",
    "unidad2/06_condiciones_kkt.html": "Región factible, curvas de nivel y candidatos evaluados con KKT.",
    "unidad2/07_metodo_penalidad.html": "Trayectoria exterior e infactibilidad del método de penalidad.",
    "unidad2/08_metodo_punto_interior.html": "Trayectoria interior y distancia a la frontera para la barrera.",
    "unidad2/09_aplicacion_modelo_lenguaje.html": "Pérdida de entrenamiento y matriz de probabilidades del modelo lineal.",
    "unidad3/01_newton_multivariado.html": "Trayectorias y convergencia de Newton y descenso en Rosenbrock.",
    "unidad3/02_bfgs.html": "Trayectoria de BFGS y norma del gradiente por iteración.",
    "unidad3/03_aplicacion_minimizacion_costos.html": "Costo de transmisión, trayectoria de Newton y componentes del costo.",
    "unidad3/04_aplicacion_volatilidad_implicita.html": "Precio de Black-Scholes y convergencia de la volatilidad implícita.",
    "unidad4/01_metodo_simplex.html": "Región factible, recorrido real de Simplex y utilidad en sus vértices.",
}

THEBE_SCRIPT = re.compile(
    r"\s*<script>const THEBE_JS_URL = .*?</script>", re.DOTALL
)
PLOT_IMAGE = re.compile(r"<img\b[^>]*\bsrc=\"(?:\.\./)*_images/[^\"]+\"[^>]*>")


def deduplicar_thebe(texto: str) -> str:
    visto = False

    def reemplazar(coincidencia: re.Match[str]) -> str:
        nonlocal visto
        if visto:
            return ""
        visto = True
        return coincidencia.group(0)

    return THEBE_SCRIPT.sub(reemplazar, texto)


def descripcion_desde_titulo(texto: str) -> str:
    coincidencia = re.search(r"<title>(.*?)</title>", texto, re.DOTALL)
    titulo = re.sub(r"\s+", " ", html.unescape(coincidencia.group(1))).strip() if coincidencia else "Métodos de Optimización"
    return f"Capítulo de INGT1030 sobre {titulo}, con formulación, código, resultados y ejercicios."


def agregar_descripcion(texto: str) -> str:
    if re.search(r'<meta\s+name="description"', texto, re.IGNORECASE):
        return texto
    descripcion = html.escape(descripcion_desde_titulo(texto), quote=True)
    return texto.replace("</head>", f'  <meta name="description" content="{descripcion}" />\n</head>', 1)


def agregar_alt(texto: str, alt: str | None) -> str:
    if alt is None:
        return texto

    def reemplazar(coincidencia: re.Match[str]) -> str:
        etiqueta = coincidencia.group(0)
        alt_escapado = html.escape(alt, quote=True)
        if re.search(r"\balt=\"[^\"]*\"", etiqueta):
            return re.sub(r"\balt=\"[^\"]*\"", f'alt="{alt_escapado}"', etiqueta, count=1)
        return etiqueta[:-1] + f' alt="{alt_escapado}">'

    return PLOT_IMAGE.sub(reemplazar, texto)


def localizar_interfaz(texto: str) -> str:
    reemplazos = {
        'document.documentElement.dataset.mode = localStorage.getItem("mode") || "";':
            'document.documentElement.dataset.mode = localStorage.getItem("mode") || "auto";',
        'document.documentElement.dataset.theme = localStorage.getItem("theme") || "";':
            'document.documentElement.dataset.theme = localStorage.getItem("theme") '
            '|| (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");',
        'aria-label="Search this book..."': 'aria-label="Buscar en este libro"',
        'placeholder="Search this book..."': 'placeholder="Buscar en este libro"',
        'title="Toggle primary sidebar"': 'title="Abrir o cerrar la navegación principal"',
        'aria-label="Toggle primary sidebar"': 'aria-label="Abrir o cerrar la navegación principal"',
        'title="Toggle secondary sidebar"': 'title="Abrir o cerrar la navegación secundaria"',
        'aria-label="Toggle secondary sidebar"': 'aria-label="Abrir o cerrar la navegación secundaria"',
        'aria-label="Main"': 'aria-label="Principal"',
        'aria-label="Launch interactive content"': 'aria-label="Abrir contenido interactivo"',
    }
    for original, traducido in reemplazos.items():
        texto = texto.replace(original, traducido)
    return texto


def procesar(directorio: Path) -> int:
    archivos = sorted(
        archivo for archivo in directorio.rglob("*.html")
        if "_static" not in archivo.relative_to(directorio).parts
    )
    if not archivos:
        raise SystemExit(f"No se encontraron archivos HTML en {directorio}")

    for archivo in archivos:
        relativo = archivo.relative_to(directorio).as_posix()
        texto = archivo.read_text(encoding="utf-8")
        texto = deduplicar_thebe(texto)
        texto = agregar_descripcion(texto)
        texto = agregar_alt(texto, ALT_BY_PAGE.get(relativo))
        texto = localizar_interfaz(texto)
        archivo.write_text(texto, encoding="utf-8")
    return len(archivos)


if __name__ == "__main__":
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else "_build/html")
    print(f"HTML posprocesado: {procesar(raiz)} archivos")
