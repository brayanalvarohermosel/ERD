import pandas as pd
import matplotlib.pyplot as plt

# Llegeix un fitxer notes.csv amb les columnes Nom, Matemàtiques, Català, Anglès.

df = pd.read_csv('notas.csv', encoding='utf-8-sig')
subjects = ['matematcas', 'catalan', 'ingles']
df[subjects] = df[subjects].apply(pd.to_numeric, errors='coerce')
df['Media'] = df[subjects].mean(axis=1)

plt.figure(figsize=(10, 6))
bars = plt.bar(df['nombre'].astype(str), df['Media'], color='skyblue')
plt.ylabel('Nota media')
plt.title('Nota media por alumno')
plt.ylim(0, 10)
plt.xticks(rotation=45, ha='right')

for bar, val in zip(bars, df['Media']):
    plt.text(bar.get_x() + bar.get_width() / 2, val + 0.1, f'{val:.1f}', ha='center', va='bottom')

plt.tight_layout()
plt.show()