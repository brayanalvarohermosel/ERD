import numpy as np
import matplotlib.pyplot as plt

plt.style.use("seaborn")
def plot_habits():
    categories = ["Son", "Estudis", "Esport", "Pantalles"]
    hours = [56, 12, 4, 20]
    colors = ["#2E86AB", "#F6C85F", "#6F4E7C", "#E4572E"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(categories, hours, color=colors)
    ax.set_title("Hàbits setmanals (hores)")
    ax.set_ylabel("Hores per setmana")
    ax.set_ylim(0, max(hours) * 1.2)

    for b in bars:
        h = b.get_height()
        ax.annotate(f"{h:.1f}", xy=(b.get_x() + b.get_width() / 2, h),
                    xytext=(0, 4), textcoords="offset points", ha="center", va="bottom")

def plot_height_age():
    np.random.seed(42)
    n = 30
    ages = np.random.choice([15, 16, 17, 18], size=n, p=[0.3, 0.35, 0.2, 0.15])
    heights = 150 + (ages - 15) * 4.5 + np.random.normal(0, 5, size=n)

    fig, ax = plt.subplots(figsize=(7, 5))
    sc = ax.scatter(ages, heights, c=ages, cmap="viridis", s=70, edgecolor="k", alpha=0.9)
    ax.set_title("Dispersió: Alçada vs Edat (classe)")
    ax.set_xlabel("Edat (anys)")
    ax.set_ylabel("Alçada (cm)")
    ax.grid(True, linestyle="--", alpha=0.4)

    coeffs = np.polyfit(ages, heights, 1)
    x_line = np.array([ages.min() - 0.5, ages.max() + 0.5])
    y_line = np.polyval(coeffs, x_line)
    ax.plot(x_line, y_line, color="#E4572E", lw=2, label=f"Tendència: y={coeffs[0]:.2f}x+{coeffs[1]:.1f}")
    ax.legend()

def plot_social_media():
    platforms = ["Instagram", "TikTok", "Twitter", "YouTube"]
    users = [18, 22, 5, 15]
    colors = ["#C13584", "#69C9D0", "#1DA1F2", "#FF0000"]

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(platforms, users, color=colors)
    ax.set_title("Usuaris per xarxa social (enquesta a classe)")
    ax.set_ylabel("Nombre d'usuaris")
    ax.set_ylim(0, max(users) * 1.2)

    for b in bars:
        h = b.get_height()
        ax.annotate(f"{int(h)}", xy=(b.get_x() + b.get_width() / 2, h),
                    xytext=(0, 4), textcoords="offset points", ha="center", va="bottom")

if __name__ == "__main__":
    plot_habits()
    plot_height_age()
    plot_social_media()
    plt.tight_layout()
    plt.show()