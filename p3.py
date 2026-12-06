# Práctica 3: Programación Dinámica - Algoritmos Recursivos - Monte Carlo
# Algoritmia y Estructuras de Datos Avanzadas - Curso 2026-2027

import math
import random

# =============================================================================
# I. Alineamiento de Proteínas
# =============================================================================

# I.A Alineamiento Global: Needleman-Wunsch

def needleman_wunsch_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    """
    Construye y devuelve la matriz completa de programación dinámica para el 
    alineamiento global de dos secuencias mediante el algoritmo Needleman-Wunsch.

    La matriz resultante tiene dimensiones (len(seq2) + 1) x (len(seq1) + 1), 
    donde seq1 se desarrolla a lo largo de las columnas y seq2 a lo largo de las filas.

    :param seq1: Primera secuencia a alinear (desarrollada en columnas).
    :param seq2: Segunda secuencia a alinear (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia de caracteres.
    :param mismatch: Penalización por diferencia de caracteres.
    :param gap: Penalización por introducción de hueco (gap).
    :return: Matriz de programación dinámica (lista de listas de enteros).
    """
    columnas = len (seq1 )+ 1
    filas = len (seq2 )+ 1
    matriz = []
    for i in range(filas):
        matriz.append([])
        for j in range (columnas):
            if i == 0:
                matriz[i].append(j*gap)
            elif j == 0:
                matriz[i].append(i*gap)
            else:
                if seq2 [i-1] == seq1[j-1]:
                    diagonal = matriz [i-1] [j-1] + match

                else:
                    diagonal = matriz [i-1][j-1] + mismatch

                arriba = matriz [i-1] [j] + gap
                izquierda = matriz [i] [j-1] + gap

                mayor = max (diagonal, izquierda, arriba)
                matriz [i].append(mayor)

    return matriz


        


def needleman_wunsch_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:
    """
    Reconstruye las secuencias alineadas globalmente y calcula el score total a partir 
    de la matriz de programación dinámica de Needleman-Wunsch mediante backtracking.

    El backtracking comienza en la esquina inferior derecha (len(seq2), len(seq1)) y 
    recorre la matriz hasta la esquina superior izquierda (0, 0). 
    En la estructura de la matriz, seq1 se desarrolla en columnas y seq2 en filas.

    :param matrix: Matriz de programación dinámica previamente calculada.
    :param seq1: Primera secuencia original (desarrollada en columnas).
    :param seq2: Segunda secuencia original (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Tupla con (aligned_seq1, aligned_seq2, total_score).
    """
    alinged_seq1 = []
    alinged_seq2 = []
    i = len(seq2)
    j = len(seq1)
    while i > 0 or j > 0:
        if (
            i > 0
            and j > 0
            and matrix[i][j]
            == matrix[i - 1][j - 1]
            + (match if seq2[i - 1] == seq1[j - 1] else mismatch)
        ):
            alinged_seq1.append(seq1[j - 1])
            alinged_seq2.append(seq2[i - 1])
            i -= 1
            j -= 1
        elif i > 0 and matrix[i][j] == matrix[i - 1][j] + gap:
            alinged_seq1.append('-')
            alinged_seq2.append(seq2[i - 1])
            i -= 1
        elif j > 0 and matrix[i][j] == matrix[i][j - 1] + gap:
            alinged_seq2.append('-')
            alinged_seq1.append(seq1[j - 1])
            j -= 1

    return (
        ''.join(alinged_seq1[::-1]),
        ''.join(alinged_seq2[::-1]),
        matrix[len(seq2)][len(seq1)],
    )



    

# I.B Alineamiento Local: Smith-Waterman

def smith_waterman_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    """
    Construye y devuelve la matriz de programación dinámica para el alineamiento 
    local de dos secuencias mediante el algoritmo Smith-Waterman.

    Aplica inicialización a ceros en los bordes (primera fila y primera columna) 
    y truncamiento a cero en cada celda para evitar valores negativos. 
    La matriz tiene dimensiones (len(seq2) + 1) x (len(seq1) + 1), donde seq1 se 
    desarrolla a lo largo de las columnas y seq2 a lo largo de las filas.

    :param seq1: Primera secuencia a alinear (desarrollada en columnas).
    :param seq2: Segunda secuencia a alinear (desarrollada en filas).
    :param match: Puntuación por coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Matriz de programación dinámica local (lista de listas de enteros).
    """
    columnas = len (seq1 )+ 1
    filas = len (seq2 )+ 1
    matriz = []
    for i in range(filas):
        matriz.append([])
        for j in range (columnas):
            if i == 0 or j == 0:
                matriz[i].append(0)
            else:
                if seq2 [i-1] == seq1[j-1]:
                    diagonal = matriz [i-1] [j-1] + match

                else:
                    diagonal = matriz [i-1][j-1] + mismatch

                arriba = matriz [i-1] [j] + gap
                izquierda = matriz [i] [j-1] + gap

                mayor = max (0,diagonal, izquierda, arriba)
                matriz [i].append(mayor)

    return matriz


def smith_waterman_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:
    """
    Reconstruye el alineamiento local óptimo y su puntuación a partir de la matriz 
    de Smith-Waterman mediante backtracking.

    Localiza el valor máximo global en la matriz y realiza el backtracking hasta 
    alcanzar una celda con valor 0. En la matriz, seq1 se desarrolla en columnas 
    y seq2 en filas.

    :param matrix: Matriz de programación dinámica local previamente calculada.
    :param seq1: Primera secuencia original (desarrollada en columnas).
    :param seq2: Segunda secuencia original (desarrollada en filas).
    :param match: Puntuación por coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Tupla con (sub_seq1, sub_seq2, max_score).
    """
    max_score = 0
    alinged_seq1 = []
    alinged_seq2 = []
    i = 0
    j = 0


    for f in range(len(matrix)):
        for c in range(len(matrix[0])):
            if matrix[f][c] > max_score:
                max_score = matrix[f][c]
                i = f
                j = c



    while (i > 0 or j > 0) and matrix[i][j] > 0:
        if (i > 0 and j > 0 and matrix[i][j] == matrix[i - 1][j - 1] + (match if seq2[i - 1] == seq1[j - 1] else mismatch)):
            alinged_seq1.append(seq1[j - 1])
            alinged_seq2.append(seq2[i - 1])
            i -= 1
            j -= 1
        elif i > 0 and matrix[i][j] == matrix[i - 1][j] + gap:
            alinged_seq1.append('-')
            alinged_seq2.append(seq2[i - 1])
            i -= 1
        elif j > 0 and matrix[i][j] == matrix[i][j - 1] + gap:
            alinged_seq2.append('-')
            alinged_seq1.append(seq1[j - 1])
            j -= 1

    return (
        ''.join(alinged_seq1[::-1]),
        ''.join(alinged_seq2[::-1]),
        max_score,
    )


# =============================================================================
# II. Optimización de Rutas en una Cuadrícula
# =============================================================================

# II.A Recursividad Ingenua (Enfoque de Fuerza Bruta)

def min_path_recursive(grid: list[list[int]], i: int, j: int) -> int:
    """
    Calcula el coste mínimo para alcanzar la celda (i, j) desde el origen (0, 0) 
    utilizando una estrategia recursiva pura (fuerza bruta sin memoización).

    :param grid: Matriz rectangular de costes numéricos enteros.
    :param i: Índice de la fila de la celda destino.
    :param j: Índice de la columna de la celda destino.
    :return: Coste acumulado mínimo para llegar a la celda (i, j).
    """
    if i == 0 and j == 0:
        return grid[i][j]
    else:
        if i == 0:
            coste = min_path_recursive(grid, i,j-1)
        elif j == 0:
            coste = min_path_recursive(grid, i-1,j)
        else:
            coste = min (min_path_recursive(grid, i-1,j), min_path_recursive(grid, i, j-1))

        return grid[i][j] + coste


# II.B Programación Dinámica (Enfoque Bottom-Up)

def min_path_dp(grid: list[list[int]]) -> tuple[int, list[list[int]]]:
    """
    Calcula el coste mínimo para ir desde la celda (0, 0) hasta (N-1, M-1) 
    mediante programación dinámica ascendente (bottom-up).

    :param grid: Matriz de costes de dimensiones N x M.
    :return: Tupla con el coste mínimo global (int) y la matriz dp de costes acumulados.
    """
    n = len(grid)
    m = len (grid[0])
    dp = []
    for i in range(n):
        dp.append([])
        for j in range (m):
            if i == 0 and j == 0:
                dp[i].append (grid[0][0])
            elif i == 0:
                dp[i].append(grid[i][j] + dp[i][j - 1])
            elif j == 0:
                dp[i].append(grid[i][j] + dp[i - 1][j])
            else:
                dp[i].append(grid[i][j] + min(dp[i - 1][j], dp[i][j - 1]))
    return dp[n - 1][m - 1], dp
    
# II.C Reconstrucción de la Ruta Óptima

def get_optimal_path(grid: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    """
    Reconstruye la secuencia exacta de coordenadas (0, 0) ... (N-1, M-1) que forman 
    el camino de coste mínimo en la cuadrícula.

    Invoca internamente a min_path_dp(grid) para generar la matriz de costes acumulados.

    :param grid: Matriz original de costes.
    :return: Tupla con el coste total mínimo y la lista de coordenadas (i, j) de la ruta.
    """
    coste_minimo, dp = min_path_dp(grid)
    i = len(grid) - 1
    j = len(grid[0]) - 1
    ruta = [(i, j)]
    while i > 0 or j > 0:
        if i == 0:
            j -= 1
        elif j == 0:
            i -= 1
        elif dp[i - 1][j] <= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
        ruta.append((i, j))
    ruta.reverse()
    return coste_minimo, ruta

# =============================================================================
# III. Simulación de Movimiento y Difusión mediante Caminata Aleatoria (Random Walk)
# =============================================================================

# III.A El comportamiento de una partícula individual

def simulate_single_walk(steps: int) -> tuple[float, float, float]:
    """
    Simula la trayectoria bidimensional de una sola partícula que parte desde el origen (0.0, 0.0) 
    y da un número determinado de pasos en direcciones aleatorias uniformes [0, 2*pi).

    :param steps: Número de pasos a simular.
    :return: Tupla con la posición final (x, y) y la distancia euclidiana final al origen.
    """
    x = 0.0
    y = 0.0
    for _ in range(steps):
        angulo = random.uniform(0.0, 2.0 * math.pi)
        x += math.cos(angulo)
        y += math.sin(angulo)
    distancia = math.hypot(x, y)
    return x, y, distancia

# III.B El enfoque de Monte Carlo y la Ley de Difusión

def monte_carlo_diffusion_simulation(num_particles: int, num_steps: int) -> float:
    """
    Aplica el método de Monte Carlo simulando un conjunto masivo de partículas independientes 
    para calcular la Distancia Cuadrática Media (R^2).

    :param num_particles: Número total de partículas independientes a simular.
    :param num_steps: Número de pasos por caminata.
    :return: Valor de la Distancia Cuadrática Media (R^2).
    """
    suma_r2 = 0.0
    for _ in range(num_particles):
        _, _, r = simulate_single_walk(num_steps)
        suma_r2 += r ** 2
    return suma_r2 / num_particles

# III.C Confinamiento y barreras absorbentes

def simulate_particle_with_barrier(steps: int, max_radius: float) -> bool:
    """
    Simula la caminata paso a paso de una partícula evaluando en cada paso si supera 
    un radio límite (barrera absorbente).

    :param steps: Número máximo de pasos.
    :param max_radius: Radio límite de la barrera desde el origen.
    :return: True si la partícula cruza la barrera en algún paso, False en caso contrario.
    """
    x = 0.0
    y = 0.0
    for _ in range(steps):
        angulo = random.uniform(0.0, 2.0 * math.pi)
        x += math.cos(angulo)
        y += math.sin(angulo)
        if math.hypot(x, y) > max_radius:
            return True
    return False

def calculate_escape_probability(num_particles: int, num_steps: int, max_radius: float) -> float:
    """
    Estima la probabilidad de escape de un conjunto de partículas en presencia 
    de una barrera absorbente mediante el método de Monte Carlo.

    :param num_particles: Número de partículas a simular.
    :param num_steps: Número máximo de pasos por partícula.
    :param max_radius: Radio de la barrera absorbente.
    :return: Probabilidad de escape expresada en el intervalo [0.0, 1.0].
    """
    escapes = 0
    for _ in range(num_particles):
        if simulate_particle_with_barrier(num_steps, max_radius):
            escapes += 1
    return escapes / num_particles