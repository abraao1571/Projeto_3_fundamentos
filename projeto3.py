def cadastro(dicionario, id, inscricao):
    
    atividade = input("dê o nome se for (palestra, minicurso, atividade): ")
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

    dicionario[id] = {"Turma": atividade, "Area": area, "Capacidade": capacidade, "Inscrito": inscricao, "Status": "Aberto"}
    print("Cadastro realizado com sucesso")
    print(f"Sala {id} da turma {atividade} na area {area} com capacidade {capacidade}")
    
    return dicionario

def consultar(dicionario):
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

ufma = {}
id_atual = 1
inscricao = 0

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