from math import pow

#CL = (2*m*g)/(ro*pow(v,2)*S)

def calcular_cl():
    g = 9.81  # acel gravidade (m/s²)
    ro = 1.225  # densidade do ar ao nível do mar (kg/m³)
    try: 
        m = float(input("Massa(kg): "))
        v = float(input("Velocidade(m/s): "))
        S = float(input("Área de asa(m²): "))
    except ValueError:
        print("Entrada inválida. Por favor, insira números válidos.")
        return
    
    cl = (2*m*g)/(ro*pow(v,2)*S)
    print(f"Coeficiente de sustentação (CL): {cl}")

calcular_cl()