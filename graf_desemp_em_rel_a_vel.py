import csv
import matplotlib.pyplot as plt
import numpy as np

def calcular_desempenho_gmps():
    # 1. definir o range de velocidades para o gráfico (pág. 31 sugere análise em cruzeiro)
    v_range = np.linspace(0, 30, 100) 
    
    potencia = int(input("Potência (500, 550, 600 ou 700W): "))
    column_map = {500: (3,4,5), 550: (6,7,8), 600: (9,10,11), 700: (12,13,14)} # Baseado na pág. 29

    if potencia not in column_map:
        print("Potência não disponível na tabela.")
        return

    ia, ib, ic = column_map[potencia]
    
    plt.figure(figsize=(12, 7))
    print(f"{'Motor':<20} | {'Hélice':<15} | {'Tração Estática (N)':<10}")
    print("-" * 55)

    with open('gmps.csv', mode='r') as csvfile:
        reader = list(csv.reader(csvfile))
        for row in reader[1:]:
            try:
                # Coeficientes do vetor [cite: 949]
                a, b, c = float(row[ia]), float(row[ib]), float(row[ic])
                motor_label = f"{row[0]} ({row[1]})"
                
                # Gerar a curva de tração T(v) = av² + bv + c 
                tracao_curva = a * v_range**2 + b * v_range + c
                
                # Plotar a linha no gráfico
                plt.plot(v_range, tracao_curva, label=motor_label)
                
                # Print de conferência (Tração estática v=0 é o coeficiente 'c')
                print(f"{row[0]:<20} | {row[1]:<15} | {c:<10.2f}")
            except (ValueError, IndexError):
                continue

    plt.title(f"Curvas de Tração - {potencia}W")
    plt.xlabel("Velocidade (m/s)")
    plt.ylabel("Tração (N)")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()

calcular_desempenho_gmps()
