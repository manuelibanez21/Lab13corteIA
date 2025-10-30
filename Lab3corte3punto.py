import random
import matplotlib.pyplot as plt
import time

# Opciones del juego
opciones = ["Piedra", "Papel", "Tijera"]

# Función que determina quién gana
def ganador(a, b):
    if a == b:
        return 0
    elif (a == "Piedra" and b == "Tijera") or (a == "Papel" and b == "Piedra") or (a == "Tijera" and b == "Papel"):
        return 1
    else:
        return 2

# Devuelve la jugada que vence a otra
def vence(jugada):
    if jugada == "Piedra": return "Papel"
    elif jugada == "Papel": return "Tijera"
    else: return "Piedra"

# Variables del juego
puntaje_A = 0
puntaje_B = 0
historial_A = []
historial_B = []
resultados = []
ronda = 0
victorias_necesarias = 10  # Debe ganar 10 rondas

# Configurar gráfico
plt.ion()
fig, ax = plt.subplots(figsize=(8, 5))
ax.set_title("Juego Piedra, Papel o Tijera (Primero en ganar 10 rondas)")
ax.set_xlabel("Rondas")
ax.set_ylabel("Puntaje acumulado")

linea_A, = ax.plot([], [], 'o-', color='blue', label='Jugador A (Ofensivo)')
linea_B, = ax.plot([], [], 'o-', color='red', label='Jugador B (Racional)')
ax.legend()

rondas = []
puntos_A = []
puntos_B = []

# Simulación hasta que uno gane 10 rondas
while puntaje_A < victorias_necesarias and puntaje_B < victorias_necesarias:
    ronda += 1

    # Estrategia del Jugador A (ofensivo)
    if len(historial_A) == 0:
        jugada_A = random.choice(opciones)
    else:
        if resultados[-1] == -1:  # Si perdió la última
            jugada_A = vence(historial_B[-1])  # Cambia a la que gana a la anterior de B
        else:
            jugada_A = random.choice(opciones)

    # Estrategia del Jugador B (racional)
    if len(historial_B) == 0:
        jugada_B = random.choice(opciones)
    else:
        if resultados[-1] == 1:  # Si perdió la última
            jugada_B = vence(historial_A[-1])  # Intenta anticiparse
        else:
            jugada_B = random.choice(opciones)

    # Determinar ganador
    r = ganador(jugada_A, jugada_B)
    if r == 1:
        puntaje_A += 1
        resultados.append(1)
        resultado_texto = "🟦 A gana"
    elif r == 2:
        puntaje_B += 1
        resultados.append(-1)
        resultado_texto = "🟥 B gana"
    else:
        resultados.append(0)
        resultado_texto = "⚪ Empate"

    historial_A.append(jugada_A)
    historial_B.append(jugada_B)

    # Actualizar listas
    rondas.append(ronda)
    puntos_A.append(puntaje_A)
    puntos_B.append(puntaje_B)

    # Actualizar gráfico dinámico
    ax.clear()
    ax.plot(rondas, puntos_A, 'o-', color='blue', label='Jugador A (Ofensivo)')
    ax.plot(rondas, puntos_B, 'o-', color='red', label='Jugador B (Racional)')
    ax.set_xlim(0, max(rondas) + 1)
    ax.set_ylim(0, max(puntaje_A, puntaje_B) + 2)
    ax.set_title(f"Ronda {ronda}: {resultado_texto}")
    ax.set_xlabel("Rondas")
    ax.set_ylabel("Puntaje acumulado")
    ax.legend()
    ax.text(max(rondas) / 2, max(puntaje_A, puntaje_B) * 0.8,
            f"A: {jugada_A} | B: {jugada_B}",
            fontsize=12, ha='center', bbox=dict(facecolor='orange', alpha=0.3))
    plt.pause(1)

plt.ioff()
plt.show()

# Mostrar resumen final en consola
print("\n=== RESULTADOS ===")
for i in range(len(rondas)):
    print(f"Ronda {i+1}: A = {historial_A[i]}, B = {historial_B[i]}, Resultado = "
          f"{'A gana' if resultados[i]==1 else 'B gana' if resultados[i]==-1 else 'Empate'}")

print(f"\nMarcador final: A = {puntaje_A} | B = {puntaje_B}")
if puntaje_A > puntaje_B:
    print("🏆 Jugador A (Ofensivo) gana la partida.")
else:
    print("🏆 Jugador B (Racional) gana la partida.")
