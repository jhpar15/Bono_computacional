import numpy as np
import matplotlib.pyplot as plt
from scipy.special import sph_harm_y 


theta = np.linspace(0, np.pi, 500)
phi = np.linspace(0, 2 * np.pi, 500)
phi, theta = np.meshgrid(phi, theta)

def plot_spherical_harmonics(ax, l_m_list, title):
    cmb_sim = np.zeros_like(phi, dtype=complex)
    for l, m, coef in l_m_list:
        cmb_sim += coef * sph_harm_y(l, m, theta, phi)
    
    cmb_real = cmb_sim.real
    
    c = ax.contourf(phi, theta, cmb_real, 100, cmap='jet')
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
    return c

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

bajos = [(2, 0, 1.0), (3, 1, 0.5), (2, -1, 0.8)]
plot_spherical_harmonics(ax1, bajos, 'Patrón dominado por multipolos bajos (l=2, 3)')

altos = [(15, 0, 1.0), (20, 5, 0.5), (18, -3, 0.8)]
plot_spherical_harmonics(ax2, altos, 'Patrón dominado por multipolos altos (l=15, 20)')

plt.tight_layout()
plt.savefig('armonicos.png', dpi=300)
plt.show()