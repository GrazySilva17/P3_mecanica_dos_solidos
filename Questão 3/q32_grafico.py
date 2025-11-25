
import numpy as np
import matplotlib.pyplot as plt

# Dados
P = 134e3             
I = 113e6             
E_al = 69e9           
E_aco = 200e9         

def deflexao_central(P, L_m, E, I):

    L_mm = L_m * 1000
    return (P * L_mm**3) / (48 * E * I)


Ls = np.arange(0, 6, 1)

# Deflexões
v_al = [deflexao_central(P, L, E_al, I) for L in Ls]
v_aco = [deflexao_central(P, L, E_aco, I) for L in Ls]

plt.style.use('dark_background')
plt.figure(figsize=(9,5))

plt.plot(Ls, v_al, color="#FD013C", linewidth=2.5, marker='o',
         markersize=6, label='Alumínio (E = 69 GPa)')
plt.plot(Ls, v_aco, color="#FFD700", linewidth=2.5, marker='s',
         markersize=6, label='Aço (E = 200 GPa)')

plt.title('Deflexão da Viga', fontsize=14, pad=15)
plt.xlabel('Comprimento L (m)', fontsize=12)
plt.ylabel('Deflexão δC (mm)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.4)
plt.legend(facecolor='#222', edgecolor='none', fontsize=10, loc='upper left')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.tight_layout()
plt.show()


