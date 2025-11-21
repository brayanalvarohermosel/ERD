import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Genera un histograma amb 100 nombres aleatoris entre 0 i 20.
data = np.random.randint(0, 21, size=100)

series = pd.Series(data)

plt.figure(figsize=(8, 5))
plt.hist(series, bins=21, edgecolor='black')
plt.title('Histograma de 100 nombres aleatoris entre 0 i 20')
plt.xlabel('Valor')
plt.ylabel('Freqüència')
plt.xticks(range(0, 21))
plt.grid(axis='y', alpha=0.75)
plt.tight_layout()
plt.show()
