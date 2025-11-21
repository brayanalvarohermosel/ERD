import matplotlib.pyplot as plt

# Temperatures mínimes i màximes d'una setmana (gràfic de línies doble)

dias = ['Lun','Mar','Mie','Jue','Vie','Sab','Dom']
temp_min = [12, 11, 13, 10, 9, 8, 11]
temp_max = [20, 22, 21, 19, 18, 17, 20]

plt.figure(figsize=(8,4))
plt.plot(dias, temp_min, marker='o', linestyle='-', color='tab:blue', label='Temp mínima')
plt.plot(dias, temp_max, marker='s', linestyle='--', color='tab:red', label='Temp màxima')
plt.title('Temperaturas minimas y maximas')
plt.xlabel('Dia')
plt.ylabel('Temperatura (°C)')
plt.grid(alpha=0.2)
plt.legend()
plt.tight_layout()
plt.show()