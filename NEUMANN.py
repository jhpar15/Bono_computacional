import numpy as np
import matplotlib.pyplot as plt
from scipy.special import yn

# 1. Definir el intervalo solicitado: 0.01 <= x <= 20
x = np.linspace(0.01, 20, 1000)

# 2. Calcular las funciones N_0(x), N_1(x) y N_2(x)
N0 = yn(0, x)
N1 = yn(1, x)
N2 = yn(2, x)

# 3. Crear la figura
plt.figure(figsize=(10, 6))

# Graficar cada función
plt.plot(x, N0, label='$N_0(x)$', color='blue')
plt.plot(x, N1, label='$N_1(x)$', color='orange')
plt.plot(x, N2, label='$N_2(x)$', color='green')

# 4. Configurar detalles estéticos y límites del gráfico
plt.axhline(0, color='black', linewidth=0.8, linestyle='--') # Línea en y=0
plt.ylim(-2.5, 1) # Limitamos Y para ver bien las oscilaciones a pesar de la divergencia
plt.xlim(0, 20)

# Títulos y etiquetas
plt.title('Funciones de Neumann $N_0(x), N_1(x), N_2(x)$')
plt.xlabel('$x$')
plt.ylabel('$N_n(x)$')
plt.legend()
plt.grid(True, alpha=0.3)

# 5. Guardar la imagen
plt.tight_layout()
plt.savefig('neumann.png', dpi=300)
plt.show()