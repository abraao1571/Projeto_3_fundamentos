# Equipe - Projeto 3 - Fundamentos da Computação
# ABRAAO FERREIRA SANTOS SILVA
# CARLOS EDUARDO DA SILVA AMORIM
# JOAO ELIVALDO BARROS MORAES


# Funções para gerenciar o cadastro e consulta de turmas
def cadastro(dicionario, id, inscricao):
    
    atividade = input("dê o nome se for (palestra, minicurso, atividade): ")
    # Usamos um loop para garantir que o usuário escolha uma área válida
    while True:
        print("Qual area pertence essa atividade")
        print("1 - Humanas/CCH")
        print("2 - Sociais/CCSO")
        print("3 - Exaltas e Tecnologia/CCET")
        print("4 - Biologicas e da Saude/CCBS")
        opcao = int(input("Escolhe opcao: "))
        if opcao == 1:
            area = "Humanas/CCH"
            break
        elif opcao == 2:
            area = "Sociais/CCSO"
            break
        elif opcao == 3:
            area = "Exaltas e Tecnologia/CCET"
            break
        elif opcao == 4:
            area = "Biologicas e da Saude/CCBS"
            break
        else:
            print("Opcao invalido, tenta novamente")

    capacidade = int(input("digita capacidade maximo da turma: "))
    
    # Usamos o dicionário para armazenar as informações da turma, incluindo a capacidade, o número de inscritos e o status da turma (Aberto ou Sem vagas).
    
    dicionario[id] = {"Turma": atividade, "Area": area, "Capacidade": capacidade, "Inscrito": inscricao, "Status": "Aberto"}
    print("Cadastro realizado com sucesso")
    print(f"Sala {id} da turma {atividade} na area {area} com capacidade {capacidade}")
    
    return dicionario

def consultar(dicionario):
    # Usamos menu para permitir que o usuário escolha entre consultar por área ou por status (Aberto ou Sem vagas). Dependendo da escolha, o programa filtra e exibe as turmas correspondentes.

    print("Menu Busca")
    print("1 - Area")
    print("2 - Turmas em Aberto")
    print("0 - Voltar")
    opcao = int(input("Escolhe opcao: "))

    if opcao == 1:
        areas = {
            1: "Humanas/CCH",
            2: "Sociais/CCSO",
            3: "Exaltas e Tecnologia/CCET",
            4: "Biologicas e da Saude/CCBS",
        }
        print(areas)
        area_opcao = int(input("Escolha uma area (1 a 4): "))
        area = areas.get(area_opcao)

        if area is None:
            print("Opcao invalida")
        else:
            encontrou = False
            for sala, info in dicionario.items():
                if info["Area"] == area:
                    print(f"Sala: {sala}, Turma: {info['Turma']}, Status: {info['Status']}, Vaga: {info['Inscrito']}/{info['Capacidade']}")
                    encontrou = True
            if not encontrou:
                print("Nenhuma turma encontrada nessa area")

    elif opcao == 2:
        encontrou = False
        for sala, info in dicionario.items():
            if info["Status"] == "Aberto":
                print(f"Sala: {sala}, Turma: {info['Turma']}, Area: {info['Area']}, Vaga: {info['Inscrito']}/{info['Capacidade']}")
                encontrou = True
        if not encontrou:
            print("Nenhuma turma em aberto")

    elif opcao == 0:
        return

    else:
        print("Opcao invalida")

    return dicionario

def inscrever(dicionario, id):
    # Usamos a função inscrever para permitir que o usuário se inscreva em uma turma específica, verificando se a turma existe e se ainda há vagas disponíveis. Se a inscrição for bem-sucedida, o número de inscritos é atualizado e o status da turma é alterado para "Sem vagas" quando atingir a capacidade máxima.
    if id not in dicionario:
        print("Sala de turma inválido.")
        return

    turma = dicionario[id]
    if turma["Status"] == "Sem vagas":
        print("Não é possível se inscrever. A turma está sem vagas.")
        return

    turma["Inscrito"] += 1
    if turma["Inscrito"] >= turma["Capacidade"]:
        turma["Status"] = "Sem vagas"

    print(f"Inscrição realizada com sucesso na turma {turma['Turma']} na area {turma['Area']}.")
    
    return dicionario
    
def relatorio(dicionario):
    # Usamos a função relatorio para gerar um relatório de lotação crítica, exibindo as turmas que estão com ocupação igual ou superior a 80% da capacidade e com status "Aberto". O relatório inclui informações sobre a sala, turma, área e a quantidade de vagas ocupadas.
    print("\n--- RELATÓRIO DE LOTAÇÃO CRÍTICA ---")
    porcentagem = 80.0
    encontrou = False
    for sala, info in dicionario.items():
        ocupacao = (info["Inscrito"] / info["Capacidade"]) * 100
        if ocupacao >= porcentagem and info["Status"] == "Aberto":
            print(f"Sala: {sala}, Turma: {info['Turma']}, Area: {info['Area']}, Vaga: {info['Inscrito']}/{info['Capacidade']} ({ocupacao:.2f}% ocupada)")
            encontrou = True    
    if not encontrou:
        print("Nenhuma turma com lotação crítica.")

    return dicionario


ufma = {} #dicionario para armazenar as turmas cadastradas
id_atual = 1 #inicializa o ID da primeira turma
inscricao = 0 #inicializa o número de inscritos em 0 para cada turma

while True:
    print("Menu opcao")
    print("1 - Cadastrar Atividade")
    print("2 - Constultar Turmas")
    print("3 - Realizar Inscricao")
    print("4 - Relatorio de lotacao critica")
    print("5 - Imprimir Turmas")
    print("0 - Sair")
    opcao = int(input("Escolhe a opcao: "))
    if opcao == 1:
        cadastro(ufma, id_atual, inscricao)
        id_atual += 1
    elif opcao == 2:
        consultar(ufma)
    elif opcao == 3:
        id_turma = int(input("Informe a sala da turma para inscrição: "))
        inscrever(ufma, id_turma)
    elif opcao == 4:
        relatorio(ufma)
    elif opcao == 5:
        print(ufma)
    elif opcao == 0:
        break
    else:
        print("Opcao invalida")