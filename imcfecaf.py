def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):
    if imc < 18.5:
        return "baixo peso"
    elif 18.5 <= imc <= 24.9:
        return "peso adequado"
    elif 25 <= imc <= 29.9:
        return "sobrepeso"
    elif 30 <= imc <= 34.9:
        return "obesidade grau I"
    elif 35 <= imc <= 39.9:
        return "obesidade grau II"
    else:
        return "obesidade grau III"

def main():
    try:
        altura = float(input("Digite sua altura em metros (ex: 1.75): "))
        peso = float(input("Digite seu peso em kg (ex: 70): "))
        
        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)

        print(f"\nSeu IMC é: {imc:.2f} kg/m²")
        print(f"Classificação: {classificacao}")
    except ValueError:
        print("Por favor, digite valores numéricos válidos para peso e altura.")

if __name__ == "__main__":
    main()
