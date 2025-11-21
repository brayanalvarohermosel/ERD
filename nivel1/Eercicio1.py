import pandas as pd
import matplotlib.pyplot as plt

# Crea un DataFrame amb 6 animals i el nombre d’exemplars d’un zoo.

zoo = {
    "animal": ["león", "tigre", "oso", "lobo", "jirafa", "elefante"],
    "exoticAnimal": [5, 7, 3, 4, 6, 8],
}

df = pd.DataFrame(zoo)

df.plot(x = "animal", y = "exoticAnimal", kind = "bar", legend = True, color = "blue")
plt.title("Animales de Zoo")
plt.ylabel("exoticos")
plt.show()