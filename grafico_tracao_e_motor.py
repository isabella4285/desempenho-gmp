#tracao e motor
import csv
import matplotlib.pyplot as plt
import numpy as np

#T(v) = av²+bv+c
tracao = []
motor = []
def calcular_tracao():
    v = float(input("Velocidade (em m/s): "))
    try:
        potencia = int(input("Potência (em W): "))
    except ValueError:
        print("Potência inválida.")
        return

    column_map = {
        500: (3, 4, 5),
        550: (6, 7, 8),
        600: (9, 10, 11),
        700: (12, 13, 14),
    }

    if potencia not in column_map:
        print("Potência inválida.")
        return

    ia, ib, ic = column_map[potencia]
    with open('gmps.csv', mode='r') as csvfile:
        reader = list(csv.reader(csvfile))

    for i, row in enumerate(reader[1:], start=1):
        if len(row) <= ic:
            print(f"Linha {i + 1} do CSV não tem colunas suficientes.")
            continue
        a = row[ia]
        b = row[ib]
        c = row[ic]
        labels()
        imprimir(a, b, c, v, i, reader)
        
    
def funcao(a, b, c, v):
    return float(a) * v**2 + float(b) * v + float(c)
def labels():
    print("    Motor      |   Hélice   | Massa GMP | Tração   ")
def imprimir(a, b, c, v, i, reader):
    T = funcao(a, b, c, v)
    print(f" {reader[i][0]} |  {reader[i][1]}  | {reader[i][2]} | {T}")
    tracao.append(T)
    motor.append(reader[i][0])
calcular_tracao()

x = np.array(motor)
y = np.array(tracao)

plt.title("Tração por Motor")
plt.xlabel("Motor")
plt.ylabel("Tração (N)")
plt.bar(x, y)
plt.show()
