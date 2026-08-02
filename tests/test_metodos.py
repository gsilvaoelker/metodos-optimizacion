import sys
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
for unidad in ("unidad1", "unidad2", "unidad3", "unidad4"):
    sys.path.insert(0, str(ROOT / unidad))

import metodos_unidad1 as m1
import metodos_unidad2 as m2
import metodos_unidad3 as m3
import metodos_unidad4 as m4


def test_biseccion_detecta_raiz_en_el_punto_medio():
    raiz, historial = m1.biseccion(lambda x: x, -1.0, 1.0, tol=1e-12)
    assert raiz == 0.0
    assert historial == [0.0]


def test_biseccion_valida_intervalo_y_no_oculta_no_convergencia():
    with pytest.raises(ValueError, match="signos opuestos"):
        m1.biseccion(lambda x: x**2 + 1, -1.0, 1.0)
    with pytest.raises(RuntimeError, match="no convergió"):
        m1.biseccion(lambda x: x - 0.3, 0.0, 1.0, tol=1e-12, max_iter=1)


def test_newton_y_secante_rechazan_denominadores_nulos():
    with pytest.raises(ZeroDivisionError):
        m1.newton_raphson(lambda x: x**2 + 1, lambda x: 2 * x, 0.0)
    with pytest.raises(ZeroDivisionError):
        m1.secante(lambda x: x**2, -1.0, 1.0)


def test_errores_relativos_permanecen_finitos_si_un_iterado_es_cero():
    errores = m1.errores_relativos([1.0, 0.0, 0.5])
    assert np.all(np.isfinite(errores))


def test_clasificacion_matricial_valida_simetria_y_tolera_redondeo():
    resultado = m1.clasificar_matriz(np.diag([1.0, -1e-16]))
    assert resultado["tipo"] == "semidefinida positiva"
    with pytest.raises(ValueError, match="simétrica"):
        m1.clasificar_matriz([[1.0, 1.0], [0.0, 1.0]])


def test_armijo_solo_devuelve_pasos_que_fueron_aceptados():
    f = lambda x: float(x @ x)
    x = np.array([1.0])
    g = 2 * x
    d = -g
    alpha = m2.busqueda_armijo(f, x, d, f(x), g)
    assert f(x + alpha * d) <= f(x) + 1e-4 * alpha * (g @ d)
    with pytest.raises(ValueError, match="dirección de descenso"):
        m2.busqueda_armijo(f, x, g, f(x), g)
    with pytest.raises(RuntimeError, match="no encontró"):
        m2.busqueda_armijo(f, x, d, f(x), g, alpha0=1.0, max_reducciones=1)


def test_parametro_alpha0_del_descenso_no_es_decorativo():
    f = lambda x: float(x @ x)
    grad = lambda x: 2 * x
    x, trayectoria, _, _ = m2.descenso_gradiente_armijo(
        f, grad, [1.0], max_iter=1, alpha0=0.25
    )
    assert trayectoria.shape == (2, 1)
    assert x == pytest.approx([0.5])


def test_newton_multivariado_usa_descenso_si_el_hessiano_es_indefinido():
    f = lambda x: float(x[0] ** 4 - x[0] ** 2 + x[1] ** 2)
    grad = lambda x: np.array([4 * x[0] ** 3 - 2 * x[0], 2 * x[1]])
    hess = lambda x: np.array([[12 * x[0] ** 2 - 2, 0.0], [0.0, 2.0]])
    x0 = np.array([0.1, 0.0])
    _, trayectoria = m3.newton_multivariado(f, grad, hess, x0, max_iter=1)
    assert f(trayectoria[-1]) < f(x0)


def test_newton_puro_puede_proteger_el_dominio():
    grad = lambda x: np.array([1.0])
    hess = lambda x: np.array([[1.0]])
    with pytest.raises(ValueError, match="x0"):
        m3.newton_puro(grad, hess, [-1.0], factible=lambda x: np.all(x > 0))
    with pytest.raises(RuntimeError, match="fuera del dominio"):
        m3.newton_puro(grad, hess, [0.5], factible=lambda x: np.all(x > 0))


def test_barrera_rechaza_inicio_infactible():
    with pytest.raises(ValueError, match="x0"):
        m2.minimizar_barrera_newton(
            lambda x: 2 * x,
            lambda x: 2.0,
            -1.0,
            factible=lambda x: x > 0,
        )


def test_simplex_resuelve_problema_acotado_y_registra_la_ruta():
    c = np.array([3.0, 2.0])
    A = np.array([[1.0, 1.0], [1.0, 0.0], [0.0, 1.0]])
    b = np.array([4.0, 2.0, 3.0])
    x, z, _, pivoteos = m4.simplex_tabular(c, A, b, verboso=False)
    assert x == pytest.approx([2.0, 2.0])
    assert z == pytest.approx(10.0)
    assert all("x" in pivoteo for pivoteo in pivoteos)
    assert pivoteos[-1]["x"] == pytest.approx(x)


def test_simplex_distingue_no_acotado_de_optimo():
    with pytest.raises(ValueError, match="no acotado"):
        m4.simplex_tabular(
            np.array([1.0, 1.0]),
            np.array([[1.0, -1.0]]),
            np.array([1.0]),
            verboso=False,
        )
    with pytest.raises(ValueError, match="b >= 0"):
        m4.simplex_tabular(
            np.array([1.0]), np.array([[1.0]]), np.array([-1.0]), verboso=False
        )
