import matplotlib.pyplot as plt
import numpy as np

def plot_exercise(minutes):
    days = np.arange(1, len(minutes) + 1)

    plt.figure(figsize=(10, 4))
    plt.plot(days, minutes, marker='o', linestyle='-', color='tab:blue')
    plt.title("Evolució dels minuts d'exercici (30 dies)")
    plt.xlabel("Dia")
    plt.ylabel("Minuts d'exercici")
    plt.xticks(days)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("evolucio_minuts_exercici.png", dpi=150)
    plt.show()

    plt.figure(figsize=(8, 4))
    bins = max(6, int(np.sqrt(len(minutes)) * 2))  # nombre de bins raonable
    plt.hist(minutes, bins=bins, color='tab:green', edgecolor='black', alpha=0.7)
    plt.title("Histograma: distribució dels minuts d'exercici")
    plt.xlabel("Minuts")
    plt.ylabel("Freqüència")
    
    mean = np.mean(minutes)
    med = np.median(minutes)
    
    plt.axvline(mean, color='red', linestyle='--', label=f"Mitjana = {mean:.1f}")
    plt.axvline(med, color='orange', linestyle=':', label=f"Mediana = {med:.1f}")
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig("histograma_minuts_exercici.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    minutes = [
        20, 30, 45, 0, 60, 25, 35, 40, 50, 20,
        15, 10, 0, 65, 55, 70, 80, 30, 20, 10,
        0, 45, 50, 35, 25, 15, 0, 60, 40, 30
    ]
    plot_exercise(minutes)