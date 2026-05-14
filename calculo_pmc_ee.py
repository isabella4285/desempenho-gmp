def main():
    opcao = int(input("Escolha a opção: \n1. Cálculo do Peso Máximo Carregado\n2.Cálculo de Eficiência Estrutural\n| "))
    match(opcao):
        case 1:
            calcular_pmc()
        case 2:
            calcular_ee()

def calcular_pmc():
    g = 9.81  # acel gravidade (m/s²)   
    try:
        Lc = float(input("Lc: "))
    except ValueError:
        print("Entrada inválida.")
        return

    # Perform calculation for PMC (Power Manifold Coefficient)
    # Replace this with the actual formula if different
    pmc = Lc/g  # Placeholder - replace with actual calculation

    print(f"Power Manifold Coefficient (PMC): {pmc}")


def calcular_ee():
    g = 9.81  # acel gravidade (m/s²)   
    try:
        CP = float(input("CP: "))
        PV = float(input("PV: "))
    except ValueError:
        print("Entrada inválida.")
        return
    ee = CP/PV  

    print(f"EEc = {ee}")


main()