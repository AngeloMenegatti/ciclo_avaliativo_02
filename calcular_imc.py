def calcular_imc(peso, altura):
    if peso <= 0 or altura <= 0:
        return -1.0
    imc = peso / (altura ** 2)
    imc = round(imc, 1)
    return imc

# imc = calcular_imc(70, 1.75)
# print(f"IMC: {imc}")

# imc2 = calcular_imc(95, 1.70)
# print(f"IMC: {imc2}")

# invalido = calcular_imc(-70, 1.75)
# print(f"IMC: {invalido}")

def classificar_imc(imc, verificar_risco=True):
    if imc < 0:
        classificacao = "IMC inválido"
    elif imc < 18.5:
        classificacao = "Abaixo do peso⚠️"
    elif imc < 25:
        classificacao = "Peso normal✅"
    elif imc < 30:
        classificacao = "Sobrepeso⚠️"
    else:
        classificacao = "Obesidade❌"
    if verificar_risco and imc >= 30:
        alerta = "Risco cardiovascular elevado❗"
    else:
        alerta = ""
    return classificacao, alerta

# classif, alerta = classificar_imc(22.9)
# print(f"{classif} {alerta}")

# classif2, alerta2 = classificar_imc(32.9)
# print(f"{classif2} {alerta2}")

# classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
# print(f"{classif3} {alerta3}")

def emitir_ficha(nome, idade, peso, altura):
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)
    ficha = f"""
            ====================================
               🏥 CLÍNICA VIDA+ — TRIAGEM
            ====================================
            Paciente : {nome}
            Idade    : {idade} anos
            Peso/Alt : {peso} kg / {altura} m
            ------------------------------------
            IMC      : {imc}
            Classificação: {classificacao} {alerta}
            ====================================
            """
    print(ficha)

emitir_ficha("Maria Souza", 34, 70, 1.75)
emitir_ficha("João Pedro", 45, 95, 1.70)