import matplotlib.pyplot as plt

# Representa amb un gràfic circular els resultats d’una enquesta (M’agrada Python, Prefereixo
# JavaScript, M’és indiferent).

opciones = ["M'agrada Python", "Prefereixo JavaScript", "M'és indiferent"]
tamany = [55, 30, 15]
explode = (0.1, 0, 0)

colors = ['#306998', '#f0db4f', '#9e9e9e']

plt.figure(figsize=(6, 6))
plt.pie(tamany, labels=opciones, autopct='%1.1f%%', startangle=140, explode=explode, colors=colors, shadow=True)
plt.title("Resultado de la enquesta")
plt.axis('equal')
plt.tight_layout()
plt.show()