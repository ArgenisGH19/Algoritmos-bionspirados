import numpy as np
import random
import operator

# --- CONFIGURACIÓN Y DATOS ---
CIUDADES = {
    'A': (0, 0), 'B': (1, 5), 'C': (5, 2), 
    'D': (7, 10), 'E': (3, 8), 'F': (6, 6)
}

# Pedir tamaño de población por teclado con validación
while True:
    try:
        POBLACION_TAMANO = int(input("Introduce el tamaño de la población: "))
        if POBLACION_TAMANO < 4:
            print("Por favor, introduce un número mayor a 4 para que la evolución tenga sentido.")
            continue
        break
    except ValueError:
        print("Error: Debes introducir un número entero.")

# Ajustes automáticos basados en la entrada
ELITISMO_TAMANO = max(1, int(POBLACION_TAMANO * 0.1)) # El 10% mejor sobrevive
TASA_MUTACION = 0.05
GENERACIONES = int(input("Ingrese el número de generaciones: "))

# --- FUNCIONES DE APOYO ---

def distancia(p1, p2):
    """Calcula la distancia euclidiana entre dos puntos."""
    return np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def calcular_fitness(ruta):
    """La aptitud es la inversa de la distancia (menos distancia = más fitness)."""
    distancia_total = 0
    for i in range(len(ruta)):
        desde = CIUDADES[ruta[i]]
        hasta = CIUDADES[ruta[(i + 1) % len(ruta)]]
        distancia_total += distancia(desde, hasta)
    return 1 / float(distancia_total)

def crear_ruta(lista_ciudades):
    """Crea un individuo aleatorio (permutación de ciudades)."""
    return random.sample(lista_ciudades, len(lista_ciudades))

def cruce_ordenado(padre1, padre2):
    """Cruce especializado para evitar ciudades repetidas."""
    inicio, fin = sorted(random.sample(range(len(padre1)), 2))
    
    seccion_p1 = padre1[inicio:fin]
    # Rellenar con genes del padre 2 que no están en la sección tomada del padre 1
    hijo = seccion_p1 + [item for item in padre2 if item not in seccion_p1]
    return hijo

def mutar(individuo, tasa):
    """Intercambia dos posiciones al azar con base en una probabilidad."""
    for i in range(len(individuo)):
        if random.random() < tasa:
            j = random.randint(0, len(individuo) - 1)
            individuo[i], individuo[j] = individuo[j], individuo[i]
    return individuo

# --- PROCESO EVOLUTIVO ---

def ejecutar_algoritmo():
    nombres_ciudades = list(CIUDADES.keys())
    # 1. Población inicial
    poblacion = [crear_ruta(nombres_ciudades) for _ in range(POBLACION_TAMANO)]
    
    print(f"\nIniciando evolución con {POBLACION_TAMANO} individuos...")
    
    for gen in range(GENERACIONES):
        # 2. Evaluar (Fitness)
        puntuaciones = [(ind, calcular_fitness(ind)) for ind in poblacion]
        puntuaciones.sort(key=operator.itemgetter(1), reverse=True)
        
        # 3. Selección con Elitismo
        nueva_poblacion = [puntuaciones[i][0] for i in range(ELITISMO_TAMANO)]
        
        # 4. Reproducción (Cruce y Mutación)
        # Tomamos los mejores de la generación actual para ser padres
        padres_potenciales = [p[0] for p in puntuaciones[:max(2, POBLACION_TAMANO // 2)]]
        
        while len(nueva_poblacion) < POBLACION_TAMANO:
            p1, p2 = random.sample(padres_potenciales, 2)
            hijo = cruce_ordenado(p1, p2)
            nueva_poblacion.append(mutar(hijo, TASA_MUTACION))
        
        poblacion = nueva_poblacion
        
        if gen % 10 == 0:
            mejor_dist = 1 / puntuaciones[0][1]
            print(f"Gen {gen:3}: Mejor distancia encontrada = {mejor_dist:.2f}")

    # Resultado final
    mejor_ruta = puntuaciones[0][0]
    print("-" * 30)
    print(f"RESULTADO FINAL:")
    print(f"Ruta: {' -> '.join(mejor_ruta)} -> {mejor_ruta[0]}")
    print(f"Distancia: {1/puntuaciones[0][1]:.2f}")

if __name__ == "__main__":
    ejecutar_algoritmo()
