import numpy as np
import matplotlib.pyplot as plt

meses = ['Gen', 'Feb', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Oct', 'Nov', 'Des']
min_temps = np.array([2, 3, 5, 8, 12, 15, 17, 17, 13, 9, 5, 3])
max_temps = np.array([8, 10, 13, 17, 21, 25, 28, 28, 24, 18, 12, 9])

mean_temps = (min_temps + max_temps) / 2

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), constrained_layout=True)

ax1.plot(meses, min_temps, marker='o', color='tab:blue', label='Temp mínima')
ax1.plot(meses, max_temps, marker='o', color='tab:red', label='Temp màxima')
ax1.set_title('Temperaturas minimas y maximas (12 meses)')
ax1.set_ylabel('Temperatura (°C)')
ax1.legend()
ax1.grid(True, linestyle='--', alpha=0.5)

bar_colors = plt.cm.viridis((mean_temps - mean_temps.min()) / (mean_temps.ptp() + 1e-6))
ax2.bar(meses, mean_temps, color=bar_colors)
ax2.set_title('Temperatura mitjana per mes')
ax2.set_ylabel('Temperatura mitjana (°C)')
ax2.grid(axis='y', linestyle='--', alpha=0.5)

plt.savefig('temperaturas_plots.png', dpi=150)
plt.show()