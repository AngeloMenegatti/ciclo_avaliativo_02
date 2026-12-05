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

def calcular_imc_medio(lista_imcs):
    if not lista_imcs:
        return 0

    sum_icm = 0
    for icm in lista_imcs:
        sum_icm = sum_icm + icm

    avarage = sum_icm / len(lista_imcs)
    avarage = round(avarage, 1)
    return avarage

# classif, alerta = classificar_imc(22.9)
# print(f"{classif} {alerta}")

# classif2, alerta2 = classificar_imc(32.9)
# print(f"{classif2} {alerta2}")

# classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
# print(f"{classif3} {alerta3}")

def contar_classificacoes(lista_imcs):
    low = 0
    medium = 0
    high = 0
    over_high = 0

    for imc in lista_imcs:
        if imc < 18.5:
            low += 1
        elif imc < 25:
            medium += 1
        elif imc < 30:
            high += 1
        else:
            over_high += 1
    return low, medium, high, over_high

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

def relatorio_diario_clinica(nome_unidade, lista_imcs):
    print("==================================")
    print("  RELATÓRIO — TURNO:", nome_unidade  )
    print("==================================")

    if len(lista_imcs) == 0:
        print("Nenhum paciente registrado até o momento")
    avarage = calcular_imc(lista_imcs)
    low, medium, high, over_high = contar_classificacoes(lista_imcs)
    total = len(lista_imcs)

    print(" Pacientes triados :", total)
    print(" IMC médio         :", avarage)
    print("----------------------------------")
    print(" Abaixo do peso    :", low)
    print(" Peso normal       :", medium)
    print(" Sobrepeso         :", high)
    print(" Obesidade         :", over_high)
    print("==================================")


imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diario_clinica("Manhã", imcs_manha)

print()

relatorio_diario_clinica("Tarde", [])
