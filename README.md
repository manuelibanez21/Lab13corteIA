# README – Algoritmos Heurísticos y Simulaciones con IA

Este repositorio contiene tres implementaciones de algoritmos relacionados con heurísticas, optimización y simulación de estrategias inteligentes:

- **Hill Climbing** aplicado a una optimización de asientos circulares
- **Algoritmo voraz (Greedy)** del problema del cambio de monedas con visualización dinámica
- **Simulación inteligente** del juego Piedra–Papel–Tijera con estrategias adaptativas

Cada uno incluye código funcional, visualización de resultados y explicación de su lógica.

## 🟦 1. Algoritmo Hill Climbing – Optimización de Satisfacción en Asientos

### 📌 Descripción

Este programa implementa el algoritmo Hill Climbing para encontrar una disposición óptima de personas alrededor de una mesa circular, maximizando una matriz de satisfacción entre vecinos.

- Cada permutación representa una forma posible de sentar a las personas.
- El algoritmo busca mejorar iterativamente mediante intercambios aleatorios (vecinos).

### 🔢 Funcionamiento

#### ✔ Matriz de satisfacción
Cada valor indica cómo se siente una persona junto a otra.

#### ✔ Función evaluar()
Suma la satisfacción de cada persona con su vecino izquierdo y derecho.

#### ✔ Función generar_vecino()
Cambia dos posiciones aleatoriamente para crear una solución candidata.

#### ✔ Función hill_climbing()
- Genera una solución aleatoria
- Evalúa vecinos
- Reemplaza solo si mejora
- Repite por varias iteraciones

### 🧪 Salida esperada
Disposición final: [2, 5, 1, 3, 0, 4]
Satisfacción total: 14

text

*El resultado puede variar debido al uso de aleatoriedad.*

## 🟧 2. Algoritmo Voraz del Cambio de Monedas con Gráfica Dinámica

### 📌 Descripción

Este programa resuelve el clásico problema del cambio usando un algoritmo greedy, seleccionando siempre la moneda de mayor valor posible.

Además, muestra una gráfica animada paso a paso con matplotlib.

### 🔢 Funcionamiento

#### ✔ Total a cambiar
total = 63

text

#### ✔ Denominaciones disponibles
monedas = [50, 20, 10, 5, 1]

text

#### ✔ Método greedy
En cada paso toma la moneda más grande que no exceda el valor restante.

#### ✔ Visualización dinámica
- Barra por cada moneda seleccionada
- Actualiza el restante
- Pausa de 1 segundo entre pasos

### 📈 Ejemplo de salida
Total de monedas usadas: 5
Monedas elegidas: [50, 10, 1, 1, 1]

text

*Y una gráfica paso a paso mostrando el proceso.*

## 🟥 3. Simulación con IA del Juego Piedra-Papel-Tijera (Gráfica + Estrategias)

### 📌 Descripción

Esta simulación enfrenta dos jugadores:

#### 🟦 Jugador A – Ofensivo
- Si pierde, intenta adaptarse jugando la opción que vence a la jugada anterior del rival.
- Si gana o empata, juega aleatorio.

#### 🟥 Jugador B – Racional
- Si pierde, cambia estratégicamente para anticipar el movimiento de A.
- En caso contrario, juega aleatorio.

El primero en ganar 10 rondas gana la partida.

### 📊 Visualización

El programa muestra en tiempo real:
- Gráfica con puntaje acumulado
- Jugadas de cada ronda
- Indicador de quién ganó cada punto

### 🔢 Ejemplo de salida en consola
=== RESULTADOS ===
Ronda 1: A = Papel, B = Tijera, Resultado = B gana
Ronda 2: A = Piedra, B = Papel, Resultado = B gana
...
Marcador final: A = 7 | B = 10
🏆 Jugador B (Racional) gana la partida.
