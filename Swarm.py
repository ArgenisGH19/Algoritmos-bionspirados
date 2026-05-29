import numpy as np

# =========================================================
# FUNCIÓN OBJETIVO
# =========================================================
# Esta es la función que queremos minimizar.
# En este caso:
# f(x) = x²
# El valor mínimo ideal es 0 cuando x = 0

def funcion_objetivo(x):
    return x**2


# =========================================================
# PARÁMETROS DEL ALGORITMO PSO
# =========================================================

num_particulas = 20      # Número de partículas del enjambre
num_iteraciones = 50     # Número de iteraciones

w = 0.7                  # Factor de inercia
c1 = 1.5                 # Componente cognitiva
c2 = 1.5                 # Componente social


# =========================================================
# INICIALIZACIÓN DEL ENJAMBRE
# =========================================================

# Posiciones inicial