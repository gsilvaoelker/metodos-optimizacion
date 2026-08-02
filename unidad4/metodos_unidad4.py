"""
Funciones reutilizables de la Unidad 4 — Métodos de Optimización (INGT1030).
Universidad Mayor.

Optimización lineal: método Simplex en forma tabular.
"""

import numpy as np


def simplex_tabular(c, A, b, verboso=True, max_iter=1000, tol=1e-10):
    """Resuelve   maximizar c'x   sujeto a  Ax <= b,  x >= 0
    con el método Simplex en forma tabular (tableau).

    Parte del origen, que es factible porque todas las restricciones son "<="
    con lado derecho no negativo. Por eso no hace falta el método de dos fases.

    c : coeficientes de la función objetivo (longitud n)
    A : matriz de restricciones (m x n)
    b : lado derecho de las restricciones (longitud m)

    Devuelve (x_optimo, z_optimo, n_iteraciones, pivoteos), donde pivoteos
    registra qué variable entra y cuál sale en cada iteración.
    """
    c = np.asarray(c, dtype=float)
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    if A.ndim != 2 or c.ndim != 1 or b.ndim != 1:
        raise ValueError("c y b deben ser vectores, y A debe ser una matriz")
    m, n = A.shape
    if c.size != n or b.size != m:
        raise ValueError("las dimensiones de c, A y b no son compatibles")
    if np.any(b < -tol):
        raise ValueError("simplex_tabular requiere b >= 0; use fase I en otro caso")
    if max_iter < 1 or tol <= 0:
        raise ValueError("max_iter debe ser al menos 1 y tol debe ser positiva")

    # Tabla inicial: [A | I | b] con la fila de la función objetivo (-c) abajo.
    # Las primeras n columnas son las variables de decisión; las m siguientes
    # son las variables de holgura que convierten "<=" en igualdades.
    tabla = np.zeros((m + 1, n + m + 1))
    tabla[:m, :n] = A
    tabla[:m, n:n + m] = np.eye(m)
    tabla[:m, -1] = b
    tabla[-1, :n] = -c  # costos reducidos (negativos porque maximizamos)

    base = list(range(n, n + m))  # variables básicas iniciales: las de holgura
    nombres = [f"x{j+1}" for j in range(n)] + [f"s{j+1}" for j in range(m)]

    iteracion = 0
    pivoteos = []
    while np.any(tabla[-1, :-1] < -tol):
        if iteracion >= max_iter:
            raise RuntimeError("Simplex no terminó dentro de max_iter")
        iteracion += 1

        # Regla de Bland: el menor índice elegible entra, para evitar ciclos.
        col_pivote = int(np.flatnonzero(tabla[-1, :-1] < -tol)[0])

        # Prueba de la razón mínima: variable que SALE
        razones = np.full(m, np.inf)
        for i in range(m):
            if tabla[i, col_pivote] > tol:
                razones[i] = tabla[i, -1] / tabla[i, col_pivote]
        if np.all(np.isinf(razones)):
            raise ValueError("el problema lineal es no acotado")

        razon_minima = np.min(razones)
        candidatas = np.flatnonzero(np.isclose(razones, razon_minima, atol=tol, rtol=0))
        fila_pivote = int(min(candidatas, key=lambda i: base[i]))

        pivoteos.append(
            {
                "iteracion": iteracion,
                "entra": nombres[col_pivote],
                "sale": nombres[base[fila_pivote]],
                "razon": razones[fila_pivote],
            }
        )
        if verboso:
            print(f"Iteración {iteracion}: entra {nombres[col_pivote]}, "
                  f"sale {nombres[base[fila_pivote]]}")

        # Gauss-Jordan: dejar la columna pivote como columna de la identidad
        tabla[fila_pivote] /= tabla[fila_pivote, col_pivote]
        for i in range(m + 1):
            if i != fila_pivote:
                tabla[i] -= tabla[i, col_pivote] * tabla[fila_pivote]

        base[fila_pivote] = col_pivote
        x_actual = np.zeros(n + m)
        for i, var in enumerate(base):
            x_actual[var] = tabla[i, -1]
        pivoteos[-1]["x"] = x_actual[:n].copy()

    # Las variables básicas toman el valor de la columna b; las no básicas, 0
    x = np.zeros(n + m)
    for i, var in enumerate(base):
        x[var] = tabla[i, -1]

    z_optimo = tabla[-1, -1]
    return x[:n], z_optimo, iteracion, pivoteos
