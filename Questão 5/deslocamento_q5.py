
import numpy as np
import matplotlib.pyplot as plt

# Dados 
P = 134000                    
L = 8                         
E_al = 69e9                   
E_aco = 200e9                 # Pa
I = 125e6 * 1e-12             # mm^4 -> m^4 (1 mm^4 = 1e-12 m^4)

# Vetor de posições a
a_vals = np.arange(0, 9, 1)   # 0 a 8
b_vals = L - a_vals

# Fórmula do deslocamento
def deslocamento(P, a, b, E, I, L):
    return (P * (a**2) * (b**2)) / (3 * E * I * (L**3))

# Deslocamentos
d_al = deslocamento(P, a_vals, b_vals, E_al, I, L)
d_aco = deslocamento(P, a_vals, b_vals, E_aco, I, L)

# Plot
plt.style.use('dark_background')
plt.figure(figsize=(9,5))

plt.plot(a_vals, d_al, color="#FD013C", linewidth=2.5, marker='o',
         markersize=6, label='Alumínio (E = 69 GPa)')

plt.plot(a_vals, d_aco, color="#FFD700", linewidth=2.5, marker='s',
         markersize=6, label='Aço (E = 200 GPa)')

plt.title('Deslocamento da Viga AB(m) - Teorema de Castigliano', fontsize=14, pad=15)
plt.xlabel('Posição a (m)', fontsize=12)
plt.ylabel('Deslocamento δ (m)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.4)
plt.legend(facecolor='#222', edgecolor='none', fontsize=10, loc='upper left')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.tight_layout()
plt.show()
