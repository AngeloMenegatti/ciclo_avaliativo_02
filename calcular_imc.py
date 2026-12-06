#Nota do Dev: Para a avaliação a versão final é a "requisito 5", Essa vesão não é o que foi solicitada 100%, fiz puramente por perfecionsmo.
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
        return 0.0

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

imcs_manha = [22.0, 32.9, 26.1, 17.3, 26.6, 35.9, 20.5]


def verificar_pressao(sistolica, diastolica):
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva 🚨"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão ⛔"
    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"
    else:
        return "Normal ✅"


def definir_prioridade(classif_imc, classif_pressao):
    if "🚨" in classif_pressao:
        return "URGENTE 🚨"
    elif "❌" in classif_imc or "⛔" in classif_pressao:
        return "Prioritário ⚠️"
    else:
        return "Normal"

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
            Classificação: {classificacao} | {alerta}
            ====================================
            """
    print(ficha)

emitir_ficha("Beatriz Lima", 29, 60, 1.65)
emitir_ficha("Carlos Andrade", 58, 95, 1.70)
emitir_ficha("Pedro Alves", 50, 80, 1.75)
emitir_ficha("Ana Costa", 40, 50, 1.70)
emitir_ficha("Juliana Rocha", 35, 68, 1.60)
emitir_ficha("Marcos Teixeira", 47, 110, 1.75)
emitir_ficha("Lucas Mendes", 22, 65, 1.78)

def relatorio_diario_clinica(nome_unidade, lista_imcs):
    print("==================================")
    print("  RELATÓRIO — TURNO:", nome_unidade.upper())
    print("==================================")

    if len(lista_imcs) == 0:
        print("Nenhum paciente triado ainda.")
    else:
        avarage = calcular_imc_medio(lista_imcs)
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



def montar_ficha_completa(nome, idade, peso, altura, sistolica, diastolica):
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)
    pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classificacao, pressao)

    ficha = "====================================\n"
    ficha += "  🏥 CLÍNICA VIDA+ — FICHA COMPLETA\n"
    ficha += "====================================\n"
    ficha += f"Paciente   : {nome}\n"
    ficha += f"Idade      : {idade} anos\n"
    ficha += f"IMC        : {imc} — {classificacao}\n"
    if alerta != "":
        ficha += f"Alerta IMC : {alerta}\n"
    ficha += f"Pressão    : {sistolica}/{diastolica} mmHg — {pressao}\n"
    ficha += "------------------------------------\n"
    ficha += f"PRIORIDADE : {prioridade}\n"
    ficha += "===================================="
    return ficha


def emitir_todas_as_fichas_completas():
    fichas = []
    fichas += [montar_ficha_completa("Beatriz Lima", 29, 60, 1.65, 118, 76)]
    fichas += [montar_ficha_completa("Carlos Andrade", 58, 95, 1.70, 185, 110)]
    fichas += [montar_ficha_completa("Pedro Alves", 50, 80, 1.75, 150, 85)]
    fichas += [montar_ficha_completa("Ana Costa", 40, 50, 1.70, 135, 70)]
    fichas += [montar_ficha_completa("Juliana Rocha", 35, 68, 1.60, 125, 78)]
    fichas += [montar_ficha_completa("Marcos Teixeira", 47, 110, 1.75, 138, 88)]
    fichas += [montar_ficha_completa("Lucas Mendes", 22, 65, 1.78, 110, 70)]
    return fichas


todas = emitir_todas_as_fichas_completas()

for ficha in todas:
    if "PRIORIDADE : URGENTE" in ficha:
        print(ficha)
        print()

for ficha in todas:
    if "PRIORIDADE : Prioritário" in ficha:
        print(ficha)
        print()

for ficha in todas:
    if "PRIORIDADE : Normal" in ficha:
        print(ficha)
        print()


relatorio_diario_clinica("Manhã", imcs_manha)

print()

relatorio_diario_clinica("Tarde", [])