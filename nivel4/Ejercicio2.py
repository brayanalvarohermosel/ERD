import argparse
import matplotlib.pyplot as plt
import pandas as pd

def parse_number_list(s):
    return [float(x.strip()) for x in s.split(',') if x.strip()]

def input_interactive():
    meses = []
    ingresos = []
    despeses = []
    print("Introduce datos mes a mes. Deja 'Mes' vacío para terminar.")
    while True:
        mes = input("Mes: ").strip()
        if not mes:
            break
        try:
            ingreso = float(input("Ingressos: ").strip())
            despesa = float(input("Despeses: ").strip())
        except ValueError:
            print("Valor numérico no válido. Intenta de nuevo.")
            continue
        meses.append(mes)
        ingresos.append(ingreso)
        despeses.append(despesa)
    if not meses:
        raise SystemExit("No se han introducido datos.")
    return pd.DataFrame({'Mes': meses, 'Ingressos': ingresos, 'Despeses': despeses})

def load_data_from_args(args):
    if args.meses and args.ingresos and args.despeses:
        meses = [m.strip() for m in args.meses.split(',') if m.strip()]
        ingresos = parse_number_list(args.ingresos)
        despeses = parse_number_list(args.despeses)
        if not (len(meses) == len(ingresos) == len(despeses)):
            raise ValueError("Las listas --meses, --ingresos y --despeses deben tener la misma longitud.")
        return pd.DataFrame({'Mes': meses, 'Ingressos': ingresos, 'Despeses': despeses})
    if args.sample:
        # Datos de ejemplo
        return pd.DataFrame({
            'Mes': ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun'],
            'Ingressos': [1000, 1200, 1100, 1300, 1250, 1400],
            'Despeses': [800, 950, 900, 1000, 1100, 1050]
        })
    # Si no se pasan listas ni --sample, entrar en modo interactivo
    return input_interactive()

def plot_finances(df, out_png='ingressos_despeses.png'):
    meses = df['Mes']
    ing = df['Ingressos']
    desp = df['Despeses']
    estalvi = ing - desp
    estalvi_acum = estalvi.cumsum()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    ax1.bar(meses, ing, label='Ingressos', color='#4CAF50')
    ax1.bar(meses, desp, bottom=ing, label='Despeses', color='#F44336')
    ax1.set_ylabel('€')
    ax1.set_title('Ingressos vs Despeses (barres apilades)')
    ax1.legend()
    ax1.grid(axis='y', linestyle='--', alpha=0.4)

    ax2.plot(meses, estalvi_acum, marker='o', color='#2196F3', linewidth=2, label='Estalvi acumulat')
    ax2.fill_between(meses, estalvi_acum, 0, where=(estalvi_acum>=0), interpolate=True, color='#BBDEFB', alpha=0.4)
    ax2.axhline(0, color='gray', linewidth=0.8)
    ax2.set_ylabel('€')
    ax2.set_title('Estalvi acumulat')
    ax2.grid(axis='y', linestyle='--', alpha=0.4)
    ax2.legend()

    last_val = estalvi_acum.iloc[-1]
    ax2.annotate(f'{last_val:.0f} €', xy=(len(meses)-1, last_val),
                 xytext=(0, 8), textcoords='offset points', ha='center')

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_png, dpi=150)
    print(f'Gràfics guardats a: {out_png}')
    plt.show()

def main():
    parser = argparse.ArgumentParser(description="Gràfics d'ingressos/despeses sense CSV")
    parser.add_argument('--meses', help='Llista de mesos separada per comes, p. ex: Ene,Feb,Mar')
    parser.add_argument('--ingresos', help='Llista d’ingressos separada per comes')
    parser.add_argument('--despeses', help='Llista de despeses separada per comes')
    parser.add_argument('--out', help='Fitxer PNG de sortida', default='ingressos_despeses.png')
    parser.add_argument('--sample', help='Usar dades d\'exemple', action='store_true')
    args = parser.parse_args()

    df = load_data_from_args(args)
    plot_finances(df, args.out)

if __name__ == '__main__':
    main()