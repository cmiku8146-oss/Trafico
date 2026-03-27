# archivo: grafica_flujo_horas_pico.py
import matplotlib.pyplot as plt
import os  # Para abrir automáticamente la imagen en Windows

# -----------------------------
# Datos de ejemplo: número de vehículos por hora (0 a 23)
horas = list(range(24))
vehiculos = [12, 15, 20, 18, 25, 30, 45, 60, 75, 80, 100, 120,
             130, 125, 110, 90, 85, 70, 65, 50, 40, 30, 20, 15]

# Definir horas pico: 7-9 a.m. y 5-7 p.m.
horas_pico = list(range(7, 10)) + list(range(17, 20))
vehiculos_pico = [vehiculos[h] for h in horas_pico]

# -----------------------------
# Crear la gráfica principal
plt.figure(figsize=(12, 6))
plt.plot(horas, vehiculos, marker='o', linestyle='-', color='blue', label="Flujo normal")
plt.scatter(horas_pico, vehiculos_pico, color='red', s=100, label="Hora pico")
plt.title("Flujo de vehículos por hora")
plt.xlabel("Hora del día")
plt.ylabel("Número de vehículos")
plt.xticks(horas)  # mostrar todas las horas
plt.grid(True)
plt.legend()

# Guardar la gráfica como imagen PNG
nombre_imagen = "flujo_horas_pico.png"
plt.savefig(nombre_imagen, dpi=150)

# Mostrar la gráfica en pantalla
plt.show()

# -----------------------------
# Abrir automáticamente la imagen en Windows
try:
    os.startfile(nombre_imagen)
except Exception as e:
    print(f"❌ No se pudo abrir la imagen automáticamente: {e}")

print("✅ Gráfica generada y abierta como 'flujo_horas_pico.png'.")