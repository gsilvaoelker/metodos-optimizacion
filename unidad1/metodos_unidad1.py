"""
Funciones reutilizables de la Unidad 1 — Métodos de Optimización (INGT1030).
Universidad Mayor.

Este módulo reúne los algoritmos que se usan en más de un notebook o que el
estudiante va a necesitar en talleres, controles y unidades posteriores. Los
notebooks lo importan en vez de volver a escribir el código.

Dos grupos:

  1. Raíces de ecuaciones no lineales (semana 4)
     biseccion, newton_raphson, secante, errores_relativos

  2. Clasificación de matrices simétricas (semana 7)
     es_diagonal_dominante, clasificar_matriz
"""

import numpy as np

# Tolerancia y número máximo de iteraciones por defecto, iguales a los del
# script original del curso.
TOL = 1e-10
MAX_ITER = 30


# =========================================================================
# 1. RAÍCES DE ECUACIONES NO LINEALES
# =========================================================================
def biseccion(f, a, b, tol=TOL, max_iter=MAX_ITER):
    """Método de bisección.

    Requiere una función continua y un intervalo [a, b] con una raíz en un
    extremo o un cambio de signo. Bajo esas hipótesis converge linealmente.

    Devuelve (raiz, historial), donde historial son los puntos medios c_k.
    """
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol debe ser positiva y max_iter debe ser al menos 1")

    historial = []
    fa, fb = f(a), f(b)
    if fa == 0:
        return a, [a]
    if fb == 0:
        return b, [b]
    if fa * fb > 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos")

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        historial.append(c)

        if fc == 0 or abs(b - a) / 2 <= tol:
            return c, historial

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

    raise RuntimeError("bisección no convergió dentro de max_iter")


def newton_raphson(f, df, x0, tol=TOL, max_iter=MAX_ITER):
    """Método de Newton-Raphson.

    Usa la tangente de f en cada punto: x_{k+1} = x_k - f(x_k)/f'(x_k).
    Converge muy rápido (cuadráticamente) cuando la semilla es razonable,
    pero requiere conocer (o aproximar) la derivada.

    Devuelve (raiz, historial), con historial[0] = x0.
    """
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol debe ser positiva y max_iter debe ser al menos 1")

    historial = [x0]
    x = x0

    for _ in range(max_iter):
        fx = f(x)
        if abs(fx) <= tol:
            return x, historial

        dfx = df(x)
        if dfx == 0:
            raise ZeroDivisionError("Newton-Raphson encontró f'(x) = 0")

        x_nuevo = x - fx / dfx
        if not np.isfinite(x_nuevo):
            raise FloatingPointError("Newton-Raphson produjo un iterado no finito")
        historial.append(x_nuevo)

        x = x_nuevo
        if abs(f(x)) <= tol:
            return x, historial

    raise RuntimeError("Newton-Raphson no convergió dentro de max_iter")


def secante(f, x0, x1, tol=TOL, max_iter=MAX_ITER):
    """Método de la secante.

    Como Newton-Raphson, pero reemplaza la derivada exacta por una
    aproximación usando los dos últimos puntos. Útil cuando f'(x) no está
    disponible en forma cerrada.

    Devuelve (raiz, historial), con historial[:2] = [x0, x1].
    """
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol debe ser positiva y max_iter debe ser al menos 1")

    historial = [x0, x1]
    if abs(f(x0)) <= tol:
        return x0, historial[:1]
    if abs(f(x1)) <= tol:
        return x1, historial

    for _ in range(max_iter):
        f0, f1 = f(x0), f(x1)
        denominador = f1 - f0
        if denominador == 0:
            raise ZeroDivisionError("la secante encontró f(x1) = f(x0)")

        x2 = x1 - f1 * (x1 - x0) / denominador
        if not np.isfinite(x2):
            raise FloatingPointError("la secante produjo un iterado no finito")
        historial.append(x2)

        x0, x1 = x1, x2
        if abs(f(x1)) <= tol:
            return x1, historial

    raise RuntimeError("la secante no convergió dentro de max_iter")


def errores_relativos(historial):
    """Error relativo porcentual entre iteraciones sucesivas.

    El primer valor es 100.0 por convención (no hay iteración previa con la
    cual comparar).
    """
    errs = [100.0]
    for k in range(1, len(historial)):
        denominador = max(abs(historial[k]), np.finfo(float).eps)
        errs.append(abs(historial[k] - historial[k - 1]) / denominador * 100)
    return errs


# =========================================================================
# 2. CLASIFICACIÓN DE MATRICES SIMÉTRICAS
# =========================================================================
def es_diagonal_dominante(A):
    """True si A es estrictamente diagonal dominante por filas.

    Es decir, |a_ii| > suma_{j != i} |a_ij| para toda fila i.
    """
    A = np.asarray(A, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A debe ser una matriz cuadrada")
    n = A.shape[0]
    return all(abs(A[i, i]) > sum(abs(A[i, j]) for j in range(n) if j != i) for i in range(n))


def clasificar_matriz(A, tol=None):
    """Clasifica una matriz simétrica por definitud.

    Usa las dos caracterizaciones equivalentes vistas en clase:
      (a) el signo de los autovalores;
      (b) el criterio de Sylvester (menores principales dominantes, es decir
          los determinantes de las submatrices superiores izquierdas).

    Devuelve un diccionario con las claves 'tipo', 'autovalores' y 'menores'.
    'tipo' es uno de: 'definida positiva', 'semidefinida positiva',
    'definida negativa', 'semidefinida negativa', 'indefinida'.

    Esta función solo clasifica la matriz. La interpretación en términos de
    FONC/SONC/SOSC depende del contexto (solo aplica si A es el Hessiano
    evaluado en un punto crítico) y por eso se hace en el notebook.
    """
    A = np.asarray(A, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A debe ser una matriz cuadrada")
    if not np.allclose(A, A.T):
        raise ValueError("A debe ser simétrica")

    autovalores = np.linalg.eigvalsh(A)
    n = A.shape[0]
    menores = [np.linalg.det(A[:k, :k]) for k in range(1, n + 1)]
    if tol is None:
        tol = 10 * np.finfo(float).eps * max(1.0, np.linalg.norm(A, ord=2))

    if np.all(autovalores > tol):
        tipo = "definida positiva"
    elif np.all(autovalores >= -tol):
        tipo = "semidefinida positiva"
    elif np.all(autovalores < -tol):
        tipo = "definida negativa"
    elif np.all(autovalores <= tol):
        tipo = "semidefinida negativa"
    else:
        tipo = "indefinida"

    return {"tipo": tipo, "autovalores": autovalores, "menores": menores}
