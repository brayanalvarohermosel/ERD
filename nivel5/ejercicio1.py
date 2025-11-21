import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


pedro = pd.read_csv(r'C:\Users\jeaso\Documents\ERD\nivel5\data.csv')


plt.figure(figsize=(10, 6))
sns.barplot(data=pedro, x='Col1', y='Col2', palette='viridis')
plt.title('Grafico de Barras')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.savefig('./barres.png')
plt.close()


plt.figure(figsize=(10, 6))
sns.lineplot(x='a', y='a', data=pedro, marker='o', color='blue')
plt.title('Grafico de Lineas')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.savefig('./línies.png')
plt.close()

plt.figure(figsize=(8, 8))
pedro['a'].value_counts().plot.pie(autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
plt.title('Grafico de Sectores')
plt.ylabel('a')
plt.savefig('./sectors.png')
plt.close()

plt.figure(figsize=(10, 6))
sns.boxplot(x='a', y='a', data=pedro, palette='Set2')
plt.title('Grafico Boxplot')
plt.xlabel('Categoria')
plt.ylabel('Valor')
plt.savefig('./boxplot.png')
plt.close()

plt.figure(figsize=(10, 6))
sns.scatterplot(x='a', y='a', data=pedro, hue='a', palette='deep')
plt.title('Grafico Scatter')
plt.xlabel('Eix X')
plt.ylabel('Eix Y')
plt.savefig('./scatter.png')
plt.close()