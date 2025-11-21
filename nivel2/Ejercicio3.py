import matplotlib.pyplot as plt

# Gràfic de dispersió alçada vs pes d'un grup d'alumnes

altura = [150, 160, 155, 170, 165, 158, 172, 168]
peso = [45, 60, 50, 70, 64, 55, 72, 68]

plt.figure(figsize=(6,5))
plt.scatter(altura, peso, c='tab:green', s=80, alpha=0.8)
plt.title('AAltura vs Peso')
plt.xlabel('Altura (cm)')
plt.ylabel('Peso (kg)')
plt.grid(alpha=0.2)
plt.tight_layout()
plt.show()