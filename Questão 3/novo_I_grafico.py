
import numpy as np
import matplotlib.pyplot as plt

# Dados 
P = 134e3                
I_aco = 113e6 * 1e-12        
I_al = 380e6 * 1e-12        
E_al = 69e9              
E_aco = 200e9          

# Fórmula da energia U 
def energia(P, L, E, I):
    return (P**2 * L**3) / (96 * E * I)

# Comprimentos 
Ls = np.arange(0, 6, 1)

# Energia para cada material
U_al = [energia(P, L, E_al, I_al) for L in Ls]
U_aco = [energia(P, L, E_aco, I_aco) for L in Ls]

plt.style.use('dark_background')

plt.figure(figsize=(9,5))

plt.plot(Ls, U_al, color="#FD013C", linewidth=2.5, marker='o',
         markersize=6, label='Alumínio (E=69 GPa)')
plt.plot(Ls, U_aco, color="#FFD700", linewidth=2.5, marker='s',
         markersize=6, label='Aço (E=200 GPa)')

plt.title('Energia de Deformação em AB', fontsize=14, pad=15)
plt.xlabel('Comprimento L (m)', fontsize=12)
plt.ylabel('Energia U (J)', fontsize=12)

plt.grid(True, linestyle='--', alpha=0.4)
plt.legend(facecolor='#222', edgecolor='none', fontsize=10, loc='upper left')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.tight_layout()
plt.show()
