import pandas as pd
import matplotlib.pyplot as plt

# Dibuixa un gràfic de sectors amb la distribució d’un horari setmanal (hores de son, classes,
# oci, esport, etc.).

agenda = {
    'Horas de sueño': 56,
    'Clases': 20,
    'Ocio': 30,
    'Deporte': 10,
    'Trabajo': 22,
    'Comidas': 14
}

df = pd.DataFrame(list(agenda.items()), columns=['Actividad', 'Horas'])

plt.figure(figsize=(8, 8))
plt.pie(df['Horas'], labels=df['Actividad'], autopct='%1.1f%%', startangle=140)
plt.title('Distribución del Horario Semanal')
plt.show()