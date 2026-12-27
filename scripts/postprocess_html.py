"""Correcciones deterministas sobre el HTML generado por Jupyter Book 1.x."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path


ALT_BY_PAGE = {
    "unidad1/01_series_taylor.html": "Función y polinomios de Taylor de distintos órdenes, junto al error de cada aproximación.",
    "unidad1/02_ecuaciones_no_lineales_tir.html": "VPN en función de la tasa de descuento y convergencia de la bisección, Newton–Raphson y la secante.",
    "unidad1/03_condiciones_optimalidad.html": "Curvas de nivel de la función con sus puntos estacionarios clasificados.",
    "unidad2/01_convexidad.html": "Función, cuerda entre dos puntos y diferencia entre ambas.",
    "unidad2/02_descenso_gradiente_armijo.html": "Trayectoria del descenso de gradiente sobre las curvas de nivel de Rosenbrock y norma del gradiente por iteración.",
    "unidad2/03_gradiente_conjugado.html": "Trayectorias y norma del gradiente del descenso de gradiente y de Fletcher–Reeves en la función de Rosenbrock.",
    "unidad2/04_aplicacion_localizacion_instalaciones.html": "Mapa de las tiendas con curvas de nivel del costo, iteraciones y ubicación calculada, junto a la norma del gradiente por iteración.",
    "unidad2/05_multiplicadores_lagrange.html": "Curvas de nivel de f y restricción h(x) = 0, tangentes en la solución, con los gradientes paralelos.",
    "unidad2/06_condiciones_kkt.html": "Región factible, curvas de nivel de f y puntos evaluados con las condiciones KKT.",
    "unidad2/07_metodo_penalidad.html": "Soluciones de los subproblemas de penalidad, que se acercan a la solución desde la zona infactible, y error según el parámetro.",
    "unidad2/08_metodo_punto_interior.html": "Función con barrera y sus mínimos para varios valores del parámetro, y distancia a la solución.",
    "unidad2/09_aplicacion_modelo_lenguaje.html": "Norma del gradiente durante el entrenamiento y matriz de probabilidades del modelo.",
    "unidad3/01_newton_multivariado.html": "Trayectoria de Newton sobre las curvas de nivel de Rosenbrock y norma del gradiente comparada con el descenso de gradiente.",
    "unidad3/02_bfgs.html": "Trayectorias de BFGS y Newton en la función de Rosenbrock y norma del gradiente de los tres métodos.",
    "unidad3/03_aplicacion_minimizacion_costos.html": "Curvas de nivel del costo con las iteraciones de Newton y componentes del costo según el voltaje.",
    "unidad3/04_aplicacion_volatilidad_implicita.html": "Precio de la opción según la volatilidad y convergencia de la bisección, la secante y Newton–Raphson.",
    "unidad4/01_metodo_simplex.html": "Región factible, curvas de nivel de Z y vértices recorridos por Simplex hasta el óptimo.",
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
    return f"{titulo}. Laboratorios del curso ICIE1118-001, Universidad Mayor."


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
        'aria-label="Search this book..."': 'aria-label="Buscar en el sitio"',
        'placeholder="Search this book..."': 'placeholder="Buscar en el sitio"',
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
