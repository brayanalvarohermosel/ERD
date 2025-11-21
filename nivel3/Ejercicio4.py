import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

# Genera un boxplot (diagrama de caixa) amb Seaborn per visualitzar la distribució de notes
# d’un grup d’alumnes.

np.random.seed(0)
data = pd.DataFrame({
    'Matemáticas': np.clip(np.random.normal(7, 1.5, 50), 0, 10),
    'Lengua':      np.clip(np.random.normal(6, 1.8, 50), 0, 10),
    'Ciencias':    np.clip(np.random.normal(6.5, 1.2, 50), 0, 10)
})

sns.set(style="whitegrid")
plt.figure(figsize=(8, 6))
sns.boxplot(data=data, palette="pastel")
plt.title("Distribución de notas por asignatura")
plt.ylabel("Nota")
plt.ylim(0, 10)
plt.tight_layout()
plt.show()