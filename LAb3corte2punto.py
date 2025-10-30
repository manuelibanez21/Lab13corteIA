import matplotlib.pyplot as plt
import time

# Valor total a cambiar
total = 63
# Denominaciones disponibles
monedas = [50, 20, 10, 5, 1]
# Lista para guardar las monedas elegidas
seleccion = []

restante = total

# Configuración de la figura
plt.ion()
fig, ax = plt.subplots(figsize=(8, 5))

while restante > 0:
    # Elegir la moneda más grande posible
    for m in monedas:
        if m <= restante:
            seleccion.append(m)
            restante -= m
            break
    
    # Graficar el proceso paso a paso
    ax.clear()
    ax.bar(range(len(seleccion)), seleccion, color='orange')
    ax.set_title(f"Cambio de ${total} - Restante: ${restante}")
    ax.set_xlabel("Paso")
    ax.set_ylabel("Moneda elegida")
    ax.set_xticks(range(len(seleccion)))
    ax.set_xticklabels([f"#{i+1}" for i in range(len(seleccion))])
    plt.pause(1)

plt.ioff()
plt.show()

# Mostrar resumen final
print(f"Total de monedas usadas: {len(seleccion)}")
print("Monedas elegidas:", seleccion)
