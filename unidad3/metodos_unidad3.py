"""
Funciones reutilizables de la Unidad 3 — Métodos de Optimización (INGT1030).
Universidad Mayor.

Métodos de segundo orden: Newton multivariado y cuasi-Newton BFGS.

Ambos usan la búsqueda de línea de Armijo de la Unidad 2 (`metodos_unidad2`)
en vez de volver a escribirla: es exactamente el mismo backtracking de la
semana 8.
"""

import numpy as np

from metodos_unidad2 import busqueda_armijo


def newton_multivariado(f, grad_f, hess_f, x0, tau=1e-8, max_iter=100):
    """Método de Newton multivariado con backtracking de seguridad.

        H(x_k) d_k = -grad f(x_k)     =>     x_{k+1} = x_k + alpha_k d_k

    Newton usa la CURVATURA (el Hessiano), no solo la pendiente, así que elige
    a la vez la dirección y la escala del paso. Cerca del óptimo converge
    cuadráticamente.

    El backtracking es una salvaguarda: lejos del óptimo el Hessiano puede no
    ser definido positivo y d_k podría no ser dirección de descenso. Con
    alpha = 1 el método es el de Newton puro.

    Devuelve (x_final, trayectoria).
    """
    x = np.array(x0, dtype=float)
    trayectoria = [x.copy()]

    for k in range(max_iter):
        g = grad_f(x)
        if np.linalg.norm(g) < tau:
            break

        H = hess_f(x)
        try:
            d = np.linalg.solve(H, -g)  # resolver H d = -grad f (más estable que invertir H)
        except np.linalg.LinAlgError:
            d = -g
        if g @ d >= 0:
            d = -g

        alpha = busqueda_armijo(f, x, d, f(x), g)

        x = x + alpha * d
        trayectoria.append(x.copy())

    return x, np.array(trayectoria)


def bfgs(f, grad_f, x0, tau=1e-8, max_iter=200):
    """Método cuasi-Newton BFGS (Broyden-Fletcher-Goldfarb-Shanno).

    En vez de calcular el Hessiano, construye una aproximación de su INVERSA,
    Q_k ~= H(x_k)^{-1}, actualizada en cada paso solo con gradientes:

        s_k = x_{k+1} - x_k,        y_k = grad f(x_{k+1}) - grad f(x_k)
        Q_{k+1} = (I - s y'/y's) Q_k (I - y s'/y's) + s s'/y's

    La condición de curvatura y_k' s_k > 0 garantiza que Q se mantenga
    definida positiva, y por lo tanto que p_k = -Q_k grad f(x_k) sea siempre
    dirección de descenso. Si falla, se reinicia Q = I.

    Devuelve (x_final, trayectoria, pasos), donde pasos[k] es el alpha de
    Armijo usado para ir de x_k a x_{k+1}.
    """
    n = len(x0)
    x = np.array(x0, dtype=float)
    Q = np.eye(n)  # aproximación inicial de la inversa del Hessiano: la identidad
    g = grad_f(x)
    trayectoria = [x.copy()]
    pasos = []

    for k in range(max_iter):
        if np.linalg.norm(g) < tau:
            break

        p = -Q @ g  # dirección de descenso BFGS
        if g @ p >= 0:
            Q = np.eye(n)
            p = -g
        alpha = busqueda_armijo(f, x, p, f(x), g)

        x_nuevo = x + alpha * p
        g_nuevo = grad_f(x_nuevo)

        s = x_nuevo - x
        y = g_nuevo - g

        sy = s @ y
        if sy > 1e-12:  # condición de curvatura: solo actualizamos si se cumple
            rho_k = 1.0 / sy
            I = np.eye(n)
            Q = (I - rho_k * np.outer(s, y)) @ Q @ (I - rho_k * np.outer(y, s)) + rho_k * np.outer(s, s)
        else:
            Q = np.eye(n)  # reinicio si la curvatura falla

        x, g = x_nuevo, g_nuevo
        trayectoria.append(x.copy())
        pasos.append(alpha)

    return x, np.array(trayectoria), np.array(pasos)


def newton_puro(grad_f, hess_f, x0, tol=1e-6, max_iter=50, factible=None):
    """Método de Newton sin búsqueda de línea (paso completo, alpha = 1).

        x_{k+1} = x_k - H(x_k)^{-1} grad f(x_k)

    Es la forma en que se desarrolla el método a mano en clase. Se usa en la
    aplicación de minimización de costos, donde la función es bien comportada
    y el paso completo converge sin necesidad de salvaguardas.

    Calcula el Hessiano inverso de forma explícita (en vez de resolver el
    sistema) porque el desarrollo hecho en clase muestra H^{-1} paso a paso, y
    `detalles` lo devuelve para poder reproducir esa tabla.

    Devuelve (x_final, historial, detalles).
    """
    x = np.array(x0, dtype=float)
    if factible is not None and not factible(x):
        raise ValueError("x0 debe pertenecer al dominio de la función")
    historial = [x.copy()]
    detalles = []

    for k in range(max_iter):
        grad = grad_f(x)
        if np.linalg.norm(grad) < tol:
            break

        H = hess_f(x)
        H_inv = np.linalg.inv(H)
        x_nuevo = x - H_inv @ grad
        if factible is not None and not factible(x_nuevo):
            raise RuntimeError("Newton puro produjo un iterado fuera del dominio")

        detalles.append(
            {
                "iteracion": k + 1,
                "x": x.copy(),
                "grad": grad,
                "H": H,
                "H_inv": H_inv,
                "x_nuevo": x_nuevo.copy(),
            }
        )

        x = x_nuevo
        historial.append(x.copy())

    return x, np.array(historial), detalles
