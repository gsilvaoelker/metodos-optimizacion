"""Validación adversarial del artefacto HTML que se va a publicar."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Inspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.description = False
        self.lang_es = False
        self.plot_alts: list[str | None] = []
        self.recursos: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        datos = dict(attrs)
        if tag == "html":
            self.lang_es = datos.get("lang") == "es"
        elif tag == "meta" and datos.get("name", "").lower() == "description":
            self.description = bool(datos.get("content", "").strip())
        elif tag == "img" and "_images/" in (datos.get("src") or ""):
            self.plot_alts.append(datos.get("alt"))
        if tag in {"a", "link"} and datos.get("href"):
            self.recursos.append(datos["href"] or "")
        elif tag in {"img", "script"} and datos.get("src"):
            self.recursos.append(datos["src"] or "")


def recurso_local_existe(html: Path, raiz: Path, referencia: str) -> bool:
    partes = urlsplit(referencia)
    if partes.scheme or partes.netloc or not partes.path:
        return True
    destino = Path(unquote(partes.path))
    if destino.is_absolute():
        destino = raiz / destino.relative_to("/")
    else:
        destino = html.parent / destino
    if destino.is_dir():
        destino = destino / "index.html"
    return destino.exists()


def paginas_publicas(raiz: Path) -> list[Path]:
    return sorted(
        archivo for archivo in raiz.rglob("*.html")
        if "_static" not in archivo.relative_to(raiz).parts
    )


def validar(raiz: Path) -> list[str]:
    errores: list[str] = []
    archivos = paginas_publicas(raiz)
    if len(archivos) != 23:
        errores.append(f"Se esperaban exactamente 23 páginas HTML; hay {len(archivos)}")

    for archivo in archivos:
        relativo = archivo.relative_to(raiz)
        texto = archivo.read_text(encoding="utf-8")
        if "conflicted copy" in archivo.name:
            errores.append(f"{relativo}: copia en conflicto dentro del artefacto")
        inspector = Inspector()
        inspector.feed(texto)

        if texto.count("const THEBE_JS_URL") > 1:
            errores.append(f"{relativo}: declaración THEBE duplicada")
        if 'dataset.mode = localStorage.getItem("mode") || "";' in texto:
            errores.append(f"{relativo}: el tema visual parte de un modo inválido")
        if "FigureCanvasAgg is non-interactive" in texto:
            errores.append(f"{relativo}: el gráfico no se renderizó")
        if relativo.as_posix() != "index.html" and not inspector.description:
            errores.append(f"{relativo}: falta meta description")
        if relativo.as_posix() != "index.html" and not inspector.lang_es:
            errores.append(f"{relativo}: el idioma HTML no es español")
        controles_ingles = (
            "Search this book...",
            "Toggle primary sidebar",
            'aria-label="Main"',
            "Launch interactive content",
        )
        if any(control in texto for control in controles_ingles):
            errores.append(f"{relativo}: quedan controles principales en inglés")
        for alt in inspector.plot_alts:
            if not alt or "_images/" in alt or re.fullmatch(r"[0-9a-f_-]+\.png", alt):
                errores.append(f"{relativo}: texto alternativo de gráfico inválido: {alt!r}")
        for referencia in inspector.recursos:
            if not recurso_local_existe(archivo, raiz, referencia):
                errores.append(f"{relativo}: recurso local roto: {referencia}")
    return errores


if __name__ == "__main__":
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else "_build/html")
    errores = validar(raiz)
    if errores:
        print("\n".join(f"ERROR: {error}" for error in errores))
        raise SystemExit(1)
    print(f"Sitio validado: {len(paginas_publicas(raiz))} páginas públicas")
