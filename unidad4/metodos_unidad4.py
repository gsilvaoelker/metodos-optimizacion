"""
Funciones reutilizables de la Unidad 4 — Métodos de Optimización (INGT1030).
Universidad Mayor.

Optimización lineal: método Simplex en forma tabular.
"""

import numpy as np


def simplex_tabular(c, A, b, verboso=True):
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
    m, n = A.shape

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
    while np.any(tabla[-1, :-1] < -1e-10):
        iteracion += 1

        # Variable que ENTRA: la del costo reducido más negativo
        col_pivote = np.argmin(tabla[-1, :-1])

        # Prueba de la razón mínima: variable que SALE
        razones = np.full(m, np.inf)
        for i in range(m):
            if tabla[i, col_pivote] > 1e-10:
                razones[i] = tabla[i, -1] / tabla[i, col_pivote]
        fila_pivote = np.argmin(razones)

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

    # Las variables básicas toman el valor de la columna b; las no básicas, 0
    x = np.zeros(n + m)
    for i, var in enumerate(base):
        x[var] = tabla[i, -1]

    z_optimo = tabla[-1, -1]
    return x[:n], z_optimo, iteracion, pivoteos
