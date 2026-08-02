import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted(ROOT.glob("unidad*/*.ipynb"))
MODULES = sorted(ROOT.glob("unidad*/metodos_unidad*.py"))


def source(notebook):
    return "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])


def test_catalogo_contiene_los_17_notebooks_y_su_estructura_completa():
    assert len(NOTEBOOKS) == 17
    for path in NOTEBOOKS:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        text = source(notebook)
        for heading in (
            "## Objetivo",
            "## 1. Explicación matemática",
            "## 2. Parámetros modificables",
            "## 3. Implementación",
            "## 4. Resultados numéricos",
            "## 5. Gráficos",
            "## 6. Preguntas para experimentar",
        ):
            assert heading in text, f"Falta {heading!r} en {path}"


def test_modulos_descargables_estan_fijados_por_sha256():
    hashes = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in MODULES
    }
    notebooks_con_modulos = 0
    for path in NOTEBOOKS:
        text = source(json.loads(path.read_text(encoding="utf-8")))
        if "raw.githubusercontent.com" not in text:
            continue
        notebooks_con_modulos += 1
        assert "sha256" in text.lower(), path
        for module, digest in hashes.items():
            if module in text or Path(module).name in text:
                assert digest in text, f"Hash obsoleto para {module} en {path}"
    assert notebooks_con_modulos == 15


def test_no_reaparecen_contratos_docentes_falsos_conocidos():
    armijo = (ROOT / "unidad2/02_descenso_gradiente_armijo.ipynb").read_text()
    lagrange = (ROOT / "unidad2/05_multiplicadores_lagrange.ipynb").read_text()
    simplex = (ROOT / "unidad4/01_metodo_simplex.ipynb").read_text()
    intro = (ROOT / "intro.md").read_text()

    for parameter in ("alpha0=ALPHA_INICIAL", "rho=RHO", "c1=C1"):
        assert parameter in armijo
    assert "t**2" not in lagrange
    assert "b[0]/A[0, 0]" not in simplex
    assert "es lo mismo que buscar un óptimo" not in intro
