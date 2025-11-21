import pandas as pd
import matplotlib.pyplot as plt

# Mostra l’evolució del preu d’un producte durant 10 dies amb un gràfic de línies.

product = {
    'Price': [10, 12, 11, 13, 15, 14, 16, 18, 17, 19],
    'Day': list(range(1, 11))
}

df = pd.DataFrame(product)

df.plot(x = 'Day', y = 'Price', kind = 'line', legend = True, color = 'blue')
plt.title('Evolucion de un producto en 10 dias')
plt.xlabel('Día')
plt.ylabel('Precio')
plt.show()