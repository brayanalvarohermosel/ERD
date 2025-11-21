import matplotlib.pyplot as plt

# Gràfic de barres comparant ingressos i despeses mensuals d'una família durant un any

meses = ['Gen','Feb','Mar','Abr','Mai','Jun','Jul','Ago','Set','Oct','Nov','Des']
ingresos = [2500, 2500, 2500, 2600, 2600, 2500, 2700, 2700, 2500, 2500, 2600, 2800]
gasto = [1800, 1900, 1750, 2000, 1850, 1800, 2100, 2000, 1850, 1900, 1950, 2050]

x = list(range(len(meses)))
amplada = 0.35

plt.figure(figsize=(10,5))
plt.bar([xi - amplada/2 for xi in x], ingresos, width=amplada, label='Ingressos', color='tab:blue')
plt.bar([xi + amplada/2 for xi in x], gasto, width=amplada, label='Despeses', color='tab:orange')
plt.xticks(x, meses, rotation=45)
plt.title('Ingresos vs gastos mensuals')
plt.ylabel('Euros')
plt.legend()
plt.tight_layout()
plt.show()