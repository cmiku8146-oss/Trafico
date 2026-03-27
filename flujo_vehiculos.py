# flujo_vehiculos.py
import matplotlib.pyplot as plt

# Datos de ejemplo: número de vehículos por hora (0 a 23)
horas = list(range(24))
vehiculos = [12, 15, 20, 18, 25, 30, 45, 60, 75, 80, 100, 120, 130, 125, 110, 90, 85, 70, 65, 50, 40, 30, 20, 15]

plt.figure(figsize=(12,6))
plt.plot(horas, vehiculos, marker='o', linestyle='-', color='blue')
plt.title("Flujo de vehículos por hora")
plt.xlabel("Hora del día")
plt.ylabel("Número de vehículos")
plt.grid(True)
plt.show()