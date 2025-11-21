import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Construeix un DataFrame amb les notes de 2 assignatsure de 8 alumnes.

alumnos = ['Aina','Bernat','Clara','Dani','Eva','Ferran','Gemma','Hugo']
notas = {
    'Matematicas': [8.5, 6.0, 7.0, 9.0, 5.5, 7.5, 8.0, 6.5],
    'Historia':     [7.0, 6.5, 8.0, 8.5, 6.0, 7.0, 7.5, 6.0]
}

df_notes = pd.DataFrame(notas, index=alumnos)

plt.figure(figsize=(8,5))
df_notes.plot(kind='bar', stacked=True, colormap='tab20c', figsize=(8,5))
plt.title('Notas por alumno')
plt.ylabel('Nota')
plt.xlabel('Alumno')
plt.ylim(0, 20)
plt.legend(title='Asignatura')
plt.tight_layout()
plt.show()