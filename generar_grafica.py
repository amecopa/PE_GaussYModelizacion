import numpy as np
import matplotlib.pyplot as plt

# Definir el rango de x
x = np.linspace(0, 6, 400)

# Definir las inecuaciones (despejando y)
y1 = 8 - 2*x  # 2x + y <= 8
y2 = 5 - x    # x + y <= 5

# Crear la figura
plt.figure(figsize=(8, 6))

# Dibujar las líneas
plt.plot(x, y1, label=r'$2x + y = 8$', color='blue')
plt.plot(x, y2, label=r'$x + y = 5$', color='red')

# Rellenar la región factible (intersección de condiciones)
# y debe ser menor que y1, menor que y2, y mayor que 0
y_min = np.minimum(y1, y2)
plt.fill_between(x, 0, y_min, where=(x >= 0) & (y_min >= 0), color='green', alpha=0.3, label='Región Factible')

# Marcar los vértices
vertices = [(0, 0), (4, 0), (3, 2), (0, 5)]
x_v = [v[0] for v in vertices]
y_v = [v[1] for v in vertices]
plt.scatter(x_v, y_v, color='black', zorder=5)

for v in vertices:
    plt.text(v[0] + 0.1, v[1] + 0.1, f'{v}', fontsize=10, fontweight='bold')

# Configurar el gráfico
plt.xlim(-1, 6)
plt.ylim(-1, 9)
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.title('Resolución Gráfica - Región Factible')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

# Guardar la imagen para usarla en el HTML
plt.savefig('region_factible.png', dpi=300, bbox_inches='tight')
print("Gráfica guardada como 'region_factible.png'.")
