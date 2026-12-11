# Ec_Separable_Euler
Checkpoint 7 - Ecuaciones diferenciales
# Resolución de EDO Separable: Método Analítico vs. Método de Euler

Este repositorio contiene una implementación en Python que resuelve una ecuación diferencial ordinaria  separable tanto de forma **analítica**  Y utilizando el método de Euler para comparar su precisión.

## 1. Planteamiento del Problema

Se considera el siguiente problema de valor inicial :

$$\frac{dy}{dt} = 2ty, \quad y(0) = 1$$

El objetivo es aproximar la solución en el intervalo $t \in [0, 1]$ utilizando un tamaño de paso $h = 0.2$.

---

## 2. Resolución Analítica (Separación de Variables)

1. **Separamos las variables** $y$ y $t$ a cada lado de la igualdad:
   $$\frac{1}{y}\,dy = 2t\,dt$$

2. **Integramos ambos lados** de la ecuación:
   $$\int \frac{1}{y}\,dy = \int 2t\,dt$$
   $$\ln|y| = t^2 + C$$

3. **Despejamos $y(t)$** aplicando la función exponencial:
   $$y(t) = e^{t^2 + C} = A e^{t^2}$$

4. **Aplicamos la condición inicial** $y(0) = 1$ para encontrar la constante $A$:
   $$1 = A e^{0^2} \implies A = 1$$

Por lo tanto, la **solución exacta** es:
$$y(t) = e^{t^2}$$

---


## 3. Ejecutar el código

Tener Python 3 instalado (no requiere librerías externas, solo utiliza el módulo estándar `math`).

```bash

