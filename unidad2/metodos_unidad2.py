"""
Funciones reutilizables de la Unidad 2 — Métodos de Optimización (INGT1030).
Universidad Mayor.

Métodos de primer orden y optimización con restricciones. Los notebooks de la
Unidad 3 también importan de aquí (Armijo y Rosenbrock), para no repetir código.

Contenido:

  1. Función de prueba          rosenbrock, grad_rosenbrock
  2. Búsqueda de línea          busqueda_armijo
  3. Métodos de descenso        descenso_gradiente_armijo, gradiente_conjugado_fr
  4. Restricciones              newton_sin_restricciones, minimizar_barrera_newton
"""

import numpy as np


# =========================================================================
# 1. FUNCIÓN DE PRUEBA: ROSENBROCK
# =========================================================================
def rosenbrock(x):
    """f(x1, x2) = (1 - x1)^2 + 100 (x2 - x1^2)^2.

    Valle curvo y estrecho con mínimo global en (1, 1), donde f = 0. Es el
    caso de prueba estándar para algoritmos de descenso, porque el fondo del
    valle es casi plano y obliga al método a girar.
    """
    return (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2


def grad_rosenbrock(x):
    """Gradiente analítico de la función de Rosenbrock."""
    df_dx1 = -2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0] ** 2)
    df_dx2 = 200 * (x[1] - x[0] ** 2)
    return np.array([df_dx1, df_dx2])


def hess_rosenbrock(x):
    """Hessiano analítico de la función de Rosenbrock."""
    d2f_dx1 = 2 - 400 * (x[1] - x[0] ** 2) + 800 * x[0] ** 2
    d2f_dx1dx2 = -400 * x[0]
    d2f_dx2 = 200.0
    return np.array([[d2f_dx1, d2f_dx1dx2], [d2f_dx1dx2, d2f_dx2]])


# =========================================================================
# 2. BÚSQUEDA DE LÍNEA DE ARMIJO (BACKTRACKING)
# =========================================================================
def busqueda_armijo(f, x, d, f_x, grad_x, alpha0=1.0, rho=0.5, c1=1e-4, max_reducciones=100):
    """Backtracking de Armijo: reduce alpha hasta cumplir la condición de
    descenso suficiente

        f(x + alpha*d)  <=  f(x) + c1 * alpha * grad f(x)' d

    Devuelve el paso aceptado. Es una búsqueda de línea INEXACTA: no busca el
    alpha óptimo, solo uno suficientemente bueno, que es mucho más barato.
    """
    if alpha0 <= 0:
        raise ValueError("alpha0 debe ser positivo")
    if not 0 < rho < 1:
        raise ValueError("rho debe pertenecer a (0, 1)")
    if not 0 < c1 < 1:
        raise ValueError("c1 debe pertenecer a (0, 1)")
    if max_reducciones < 1:
        raise ValueError("max_reducciones debe ser al menos 1")

    alpha = alpha0
    pendiente = grad_x @ d  # derivada direccional; debe ser < 0 si d es de descenso
    if pendiente >= 0:
        raise ValueError("d debe ser una dirección de descenso: grad_f(x)'d < 0")

    for _ in range(max_reducciones):
        if f(x + alpha * d) <= f_x + c1 * alpha * pendiente:
            return alpha
        alpha *= rho

    raise RuntimeError("Armijo no encontró un paso aceptable")


# =========================================================================
# 3. MÉTODOS DE DESCENSO DE PRIMER ORDEN
# =========================================================================
def descenso_gradiente_armijo(
    f,
    grad_f,
    x0,
    tau=1e-5,
    max_iter=5000,
    alpha0=1.0,
    rho=0.5,
    c1=1e-4,
    max_reducciones=100,
):
    """Descenso de gradiente con búsqueda de línea de Armijo.

        x_{k+1} = x_k - alpha_k * grad f(x_k)

    La dirección es la de máximo descenso, d_k = -grad f(x_k), y alpha_k se
    elige por backtracking. Se detiene cuando ||grad f(x_k)|| <= tau.

    Devuelve (x_final, trayectoria, f_vals, g_norms).
    """
    x = np.array(x0, dtype=float)
    trayectoria = [x.copy()]
    f_vals = [f(x)]
    g_norms = [np.linalg.norm(grad_f(x))]

    for k in range(max_iter):
        g = grad_f(x)
        g_norm = np.linalg.norm(g)

        if g_norm <= tau:  # criterio de parada: gradiente suficientemente pequeño
            break

        d = -g  # dirección de máximo descenso
        alpha = busqueda_armijo(
            f,
            x,
            d,
            f(x),
            g,
            alpha0=alpha0,
            rho=rho,
            c1=c1,
            max_reducciones=max_reducciones,
        )
        x = x + alpha * d

        trayectoria.append(x.copy())
        f_vals.append(f(x))
        g_norms.append(np.linalg.norm(grad_f(x)))

    return x, np.array(trayectoria), np.array(f_vals), np.array(g_norms)


def gradiente_conjugado_fr(f, grad_f, x0, tau=1e-6, max_iter=20000):
    """Gradiente conjugado de Fletcher-Reeves, con reinicio periódico.

        p_{k+1} = -grad f(x_{k+1}) + beta_k * p_k
        beta_k  = (g_{k+1}' g_{k+1}) / (g_k' g_k)

    Cada n iteraciones (n = dimensión) se reinicia beta = 0, es decir, se
    vuelve a la dirección de máximo descenso, para evitar la pérdida de
    conjugación por error de redondeo.

    Devuelve (x_final, trayectoria).
    """
    x = np.array(x0, dtype=float)
    n = len(x0)
    g = grad_f(x)
    p = -g
    trayectoria = [x.copy()]

    for k in range(max_iter):
        if np.linalg.norm(g) <= tau:
            break

        if g @ p >= 0:
            p = -g
        alpha = busqueda_armijo(f, x, p, f(x), g)
        x_nuevo = x + alpha * p
        g_nuevo = grad_f(x_nuevo)

        if (k + 1) % n == 0:
            beta_fr = 0.0  # reinicio: volver a la dirección de máximo descenso
        else:
            beta_fr = (g_nuevo @ g_nuevo) / (g @ g)

        p = -g_nuevo + beta_fr * p
        x, g = x_nuevo, g_nuevo
        trayectoria.append(x.copy())

    return x, np.array(trayectoria)


# =========================================================================
# 4. OPTIMIZACIÓN CON RESTRICCIONES
# =========================================================================
def newton_sin_restricciones(grad_f, hess_f, x0, tol=1e-8, max_iter=20):
    """Método de Newton puro (sin búsqueda de línea) para minimizar una
    función sin restricciones.

    Se usa para resolver los subproblemas del método de penalidad. Cuando la
    función penalizada es cuadrática, Newton converge en UNA sola iteración
    para cualquier valor de rho, mientras que un paso fijo de descenso se
    vuelve inestable al crecer rho (porque la curvatura crece con rho).
    """
    x = np.array(x0, dtype=float)
    for _ in range(max_iter):
        grad = grad_f(x)
        if np.linalg.norm(grad) < tol:
            return x
        x = x - np.linalg.solve(hess_f(x), grad)
    raise RuntimeError("Newton sin restricciones no convergió dentro de max_iter")


def minimizar_barrera_newton(dphi, d2phi, x0, factible, tol=1e-12, max_iter=100):
    """Método de Newton en 1D para el subproblema de barrera, con salvaguarda
    de factibilidad.

    dphi, d2phi : primera y segunda derivada de la función con barrera.
    factible    : función que devuelve True si el punto está en el interior
                  estricto de la región factible.

    La salvaguarda es imprescindible: la barrera tiene curvatura que crece sin
    límite cerca de la frontera, así que un paso completo puede saltar fuera de
    la región factible, donde la barrera ni siquiera está definida. Si eso
    ocurre, el paso se reduce a la mitad hasta volver al interior.
    """
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol debe ser positiva y max_iter debe ser al menos 1")

    x = float(x0)
    if not factible(x):
        raise ValueError("x0 debe estar en el interior estricto de la región factible")

    for _ in range(max_iter):
        curvatura = d2phi(x)
        if curvatura == 0:
            raise ZeroDivisionError("la segunda derivada de la barrera es cero")
        paso = dphi(x) / curvatura
        x_nuevo = x - paso
        for _ in range(100):
            if factible(x_nuevo):
                break
            paso /= 2.0
            x_nuevo = x - paso
        else:
            raise RuntimeError("no se pudo encontrar un paso factible")
        if abs(x_nuevo - x) < tol:
            return x_nuevo
        x = x_nuevo
    raise RuntimeError("Newton con barrera no convergió dentro de max_iter")
