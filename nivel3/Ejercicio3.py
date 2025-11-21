import matplotlib.pyplot as plt

# A partir d’un dataset amb les vendes setmanals de 3 productes diferents, fes un gràfic de línies
# múltiple on cada producte tingui un color diferent.

meses = ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5']
product_a_sales = [150, 200, 250, 300, 350]
product_b_sales = [100, 150, 200, 250, 300]
product_c_sales = [200, 250, 300, 350, 400]

plt.figure(figsize=(8, 4.5))
plt.plot(meses, product_a_sales, label='Producto A', color='tab:blue', marker='o', linewidth=2, markersize=6)
plt.plot(meses, product_b_sales, label='Producto B', color='tab:orange', marker='s', linewidth=2, markersize=6)
plt.plot(meses, product_c_sales, label='Producto C', color='tab:green', marker='^', linewidth=2, markersize=6)

plt.title('Ventas Semanales de Productos')
plt.xlabel('Meses')
plt.ylabel('Ventas')
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()