import random
N = 6

satisfaccion = [
    [0, 3, -2, 1, 4, 0],
    [3, 0, 2, -1, 0, 1],
    [-2, 2, 0, 3, 1, -1],
    [1, -1, 3, 0, 2, 2],
    [4, 0, 1, 2, 0, -2],
    [0, 1, -1, 2, -2, 0]
]


def evaluar(asiento):
    total = 0
    for i in range(N):
        persona = asiento[i]
        vecino_izq = asiento[(i - 1) % N]
        vecino_der = asiento[(i + 1) % N]
        total += satisfaccion[persona][vecino_izq]
        total += satisfaccion[persona][vecino_der]
    return total

def generar_vecino(asiento):
    nuevo = asiento[:]
    i, j = random.sample(range(N), 2)
    nuevo[i], nuevo[j] = nuevo[j], nuevo[i]
    return nuevo

def hill_climbing(iteraciones=1000):
    actual = list(range(N))          
    random.shuffle(actual)
    mejor_valor = evaluar(actual)

    for _ in range(iteraciones):
        vecino = generar_vecino(actual)
        valor_vecino = evaluar(vecino)
        if valor_vecino > mejor_valor:
            actual = vecino
            mejor_valor = valor_vecino
    return actual, mejor_valor

if __name__ == "__main__":
    mejor_sol, mejor_satisfaccion = hill_climbing(2000)
    print("Disposición final:", mejor_sol)
    print("Satisfacción total:", mejor_satisfaccion)
