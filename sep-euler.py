import math


def f(t: float, y: float) -> float:
    "Define la derivada dy/dt = 2 * t * y."
    return 2.0 * t * y


def solucion_exacta(t: float) -> float:
    "Solución analítica obtenida por separación de variables: y(t) = exp(t^2)."
    return math.exp(t ** 2)


def metodo_euler(f_derivada, t_inicio: float, t_fin: float, y0: float, h: float):
    "Aproxima la solución de dy/dt = f(t, y) usando el método de Euler."
    n_pasos = int(round((t_fin - t_inicio) / h))
    t_vals = [t_inicio + i * h for i in range(n_pasos + 1)]
    y_vals = [0.0] * (n_pasos + 1)
    y_vals[0] = y0

    for i in range(n_pasos):
        y_vals[i + 1] = y_vals[i] + h * f_derivada(t_vals[i], y_vals[i])

    return t_vals, y_vals


if __name__ == "__main__":
    t0, tf = 0.0, 1.0
    h = 0.2
    y0 = 1.0

    t, y_euler = metodo_euler(f, t0, tf, y0, h)

    print(f"{'t':>6} | {'y Euler':>12} | {'y Exacta':>12} | {'Error Abs':>12} | {'Error Rel (%)':>14}")
    print("-" * 68)

    for i in range(len(t)):
        y_real = solucion_exacta(t[i])
        error_abs = abs(y_real - y_euler[i])
        error_rel = (error_abs / y_real) * 100
        print(f"{t[i]:6.2f} | {y_euler[i]:12.6f} | {y_real:12.6f} | {error_abs:12.6f} | {error_rel:13.2f}%")
