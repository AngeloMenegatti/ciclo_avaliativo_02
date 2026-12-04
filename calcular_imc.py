def calcular_imc(peso, altura):
    if peso <= 0 or altura <= 0:
        return -1.0
    imc = peso / (altura ** 2)
    imc = round(imc, 1)
    return imc

imc = calcular_imc(70, 1.75)
print(f"IMC: {imc}")

imc2 = calcular_imc(95, 1.70)
print(f"IMC: {imc2}")

invalido = calcular_imc(-70, 1.75)
print(f"IMC: {invalido}")
