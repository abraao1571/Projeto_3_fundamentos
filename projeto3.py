# Equipe - Projeto 3 - Fundamentos da Computação
# ABRAAO FERREIRA SANTOS SILVA
# CARLOS EDUARDO DA SILVA AMORIM
# JOAO ELIVALDO BARROS MORAES


# Funções para gerenciar o cadastro e consulta de turmas
def cadastro(lista, id):
    
    atividade = input("dê o nome se for (palestra, minicurso, atividade): ")
    # Usei um loop para garantir que o usuário escolha uma área válida
    while True:
        print("Qual area pertence essa atividade")
        print("1 - Humanas/CCH")
        print("2 - Sociais/CCSO")
        print("3 - Exatas e Tecnologia/CCET")
        print("4 - Biologicas e da Saude/CCBS")
        opcao = int(input("Escolhe opcao: "))
        if opcao == 1:
            area = "Humanas/CCH"
            break
        elif opcao == 2:
            area = "Sociais/CCSO"
            break
        elif opcao == 3:
            area = "Exatas e Tecnologia/CCET"
            break
        elif opcao == 4:
            area = "Biologicas e da Saude/CCBS"
            break
        else:
            print("Opcao invalido, tenta novamente")

    capacidade = int(input("digita capacidade maximo da turma: "))
    
    # Usei o dicionário para armazenar as informações da turma, incluindo a capacidade, o número de inscritos e o status da turma (Aberto ou Sem vagas).
    
    nova_turma = {
        "id": id,
        "nome": atividade,
        "area": area,
        "capacidade": capacidade,
        "inscritos": 0,
        "status": "Aberto"
    }
    print("Cadastro realizado com sucesso")
    print(f"ID da turma: {id}, Nome da atividade: {atividade}, Area: {area}, Capacidade: {capacidade}, Inscrito: 0, Status: Aberto")
    
    lista.append(nova_turma)

    return lista

def consultar(lista_atividades):
    # Verifica antes se a lista está vazia
    if len(lista_atividades) == 0:
        print("Nenhuma atividade cadastrada no sistema.")
        return

    print("\nMenu de Busca")
    print("1 - Buscar por Area")
    print("2 - Listar por Status")
    print("0 - Voltar")
    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        print("\nQual area deseja buscar?")
        print("1 - Humanas/CCH")
        print("2 - Sociais/CCSO")
        print("3 - Exatas e Tecnologia/CCET")
        print("4 - Biologicas e da Saude/CCBS")
        area_opcao = int(input("Escolha uma area (1 a 4): "))

        if area_opcao == 1:
            area_escolhida = "Humanas/CCH"
        elif area_opcao == 2:
            area_escolhida = "Sociais/CCSO"
        elif area_opcao == 3:
            area_escolhida = "Exatas e Tecnologia/CCET"
        elif area_opcao == 4:
            area_escolhida = "Biologicas e da Saude/CCBS"
        else:
            print("Opcao de area invalida.")
            return

        encontrou = False
        for atividade in lista_atividades:
            if atividade['area'] == area_escolhida:
                print(f"ID: {atividade['id']} | Nome: {atividade['nome']} | Status: {atividade['status']} | Vagas: {atividade['inscritos']}/{atividade['capacidade']}")
                encontrou = True

        if not encontrou:
            print("Nenhuma atividade encontrada nessa area.")

    elif opcao == 2:
        print("\nQual status deseja listar?")
        print("1 - Aberto")
        print("2 - Sem vagas")
        status_opcao = int(input("Escolha o status (1 ou 2): "))

        if status_opcao == 1:
            status_escolhido = "Aberto"
        elif status_opcao == 2:
            status_escolhido = "Sem vagas"
        else:
            print("Opcao de status invalida.")
            return

        encontrou = False
        for atividade in lista_atividades:
            if atividade['status'] == status_escolhido:
                print(f"ID: {atividade['id']} | Nome: {atividade['nome']} | Area: {atividade['area']} | Vagas: {atividade['inscritos']}/{atividade['capacidade']}")
                encontrou = True

        if not encontrou:
            print(f"Nenhuma atividade com status '{status_escolhido}'.")

    elif opcao == 0:
        return

    else:
        print("Opcao invalida.")

def inscrever(lista_atividades, id_buscado):
    # Verifica se existem atividades cadastradas antes de buscar
    if len(lista_atividades) == 0:
        print("Nenhuma atividade cadastrada no sistema.")
        return

    encontrou = False

    # Percorre a lista procurando a atividade com o ID informado
    for atividade in lista_atividades:
        if atividade['id'] == id_buscado:
            encontrou = True

            # Verifica se a atividade ja atingiu a capacidade maxima
            if atividade['status'] == "Sem vagas" or atividade['inscritos'] >= atividade['capacidade']:
                print("Nao e possivel se inscrever. A atividade esta sem vagas.")
                return

            # Incrementa 1 participante
            atividade['inscritos'] += 1

            # Se atingiu o limite apos essa inscricao, muda o status automaticamente
            if atividade['inscritos'] >= atividade['capacidade']:
                atividade['status'] = "Sem vagas"

            print(f"Inscricao realizada com sucesso na atividade '{atividade['nome']}' ({atividade['area']}).")
            print(f"Vagas ocupadas: {atividade['inscritos']}/{atividade['capacidade']} | Status: {atividade['status']}")
            break  # Para o loop pois o ID ja foi encontrado

    # Se percorreu toda a lista e nao achou o ID
    if not encontrou:
        print("ID de atividade nao encontrado.")
    
def relatorio(lista_atividades):
    print("\n--- RELATORIO DE LOTACAO CRITICA ---")

    if len(lista_atividades) == 0:
        print("Nenhuma atividade cadastrada no sistema.")
        return

    porcentagem_critica = 80.0
    encontrou = False

    # Percorre todas as atividades cadastradas na lista
    for atividade in lista_atividades:
        # Evita divisao por zero caso a capacidade seja 0
        if atividade['capacidade'] > 0:
            ocupacao = (atividade['inscritos'] / atividade['capacidade']) * 100

            # Verifica se atingiu 80% ou mais e ainda esta com status Aberto
            if ocupacao >= porcentagem_critica and atividade['status'] == "Aberto":
                vagas_restantes = atividade['capacidade'] - atividade['inscritos']
                print(
                    f"ID: {atividade['id']} | "
                    f"Nome: {atividade['nome']} | "
                    f"Ocupacao: {ocupacao:.2f}% | "
                    f"Vagas restantes: {vagas_restantes}"
                )
                encontrou = True

    if not encontrou:
        print("Nenhuma atividade com lotacao critica no momento.")

    return lista_atividades

# Inicializa a lista principal que vai guardar os dicionarios de cada atividade
ufma = []
id_atual = 1  # Controla o ID sequencial automatico

# Loop principal do sistema (roda ate o usuario digitar 0)
while True:
    print("\nMENU DE OPCOES")
    print("1 - Cadastrar Atividade")
    print("2 - Consultar Atividades")
    print("3 - Realizar Inscricao")
    print("4 - Relatorio de Lotacao Critica")
    print("5 - Listar Todas as Atividades")
    print("0 - Sair")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        cadastro(ufma, id_atual)
        id_atual += 1  # Incrementa o ID para a proxima atividade

    elif opcao == 2:
        consultar(ufma)

    elif opcao == 3:
        id_atividade = int(input("Informe o ID da atividade para inscricao: "))
        inscrever(ufma, id_atividade)

    elif opcao == 4:
        relatorio(ufma)

    elif opcao == 5:
        if len(ufma) == 0:
            print("Nenhuma atividade cadastrada.")
        else:
            print("\nTODAS AS ATIVIDADES")
            for atividade in ufma:
                print(
                    f"ID: {atividade['id']} | "
                    f"Nome: {atividade['nome']} | "
                    f"Area: {atividade['area']} | "
                    f"Vagas: {atividade['inscritos']}/{atividade['capacidade']} | "
                    f"Status: {atividade['status']}"
                )

    elif opcao == 0:
        print("Encerrando o sistema...")
        break

    else:
        print("Opcao invalida, tente novamente.")
