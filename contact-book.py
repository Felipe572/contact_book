def adicionar_contato(nome, telefone, email, contato):
    nome = input("Digite o nome do contato: ")
    telefone = input("Digite o telefone do contato: ")
    email = input("Digite o email do contato: ")
    contato[nome] = {'telefone': telefone, 'email': email}
    print(f"Contato {nome} adicionado com sucesso!")
    return

def ver_contatos(contato, indice, nome, info):
    print("\nLista de Contatos:")
    if not contato:
        print("Nenhum contato disponível.")
        return
    for indice, (nome, info) in enumerate(contato.items(), start=1):
        print(f"{indice}. Nome: {nome}, Telefone: {info['telefone']}, Email: {info['email']}")
    return

def atualizar_contato(indice, contato, nome_atual='', telefone='', email=''):
    nomes = list(contato.keys())
    if 0 < indice <= len(nomes):
        nome_atual = nomes[indice - 1]
        print(f"Atualizando contato: {nome_atual}")

        nome = input("Digite o novo nome (deixe em branco para manter o atual): ") or nome_atual
        telefone = input("Digite o novo telefone (deixe em branco para manter o atual): ") or contato[nome_atual]['telefone']
        email = input("Digite o novo email (deixe em branco para manter o atual): ") or contato[nome_atual]['email']

        # Atualiza o contato
        if nome != nome_atual:
            contato[nome] = contato.pop(nome_atual)

        contato[nome]['telefone'] = telefone
        contato[nome]['email'] = email

        print(f"Contato '{nome}' atualizado com sucesso!")
    else:
        print("Índice inválido.")

def adicionar_favorito(indice, contato, contato_favorito):
    nomes = list(contato.keys())
    if 0 < indice <= len(nomes):
        nome_favorito = nomes[indice - 1]
        contato_favorito[nome_favorito] = contato[nome_favorito]
        print(f"Contato '{nome_favorito}' adicionado aos favoritos!")
    else:
        print("Índice inválido.")

def ver_favoritos(contato_favorito, indice, nome, info):
    print("\nLista de Contatos Favoritos:")
    if not contato_favorito:
        print("Nenhum contato favorito disponível.")
        return
    for indice, (nome, info) in enumerate(contato_favorito.items(), start=1):
        print(f"{indice}. Nome: {nome}, Telefone: {info['telefone']}, Email: {info['email']}")
    return

def remover_favorito(indice, contato_favorito):
    nomes = list(contato_favorito.keys())
    if 0 < indice <= len(nomes):
        nome_remover = nomes[indice - 1]
        contato_favorito.pop(nome_remover)
        print(f"Contato '{nome_remover}' removido dos favoritos!")
    else:
        print("Índice inválido.")

def deletar_contato(indice, contato):
    nomes = list(contato.keys())
    if 0 < indice <= len(nomes):
        nome_deletar = nomes[indice - 1]
        contato.pop(nome_deletar)
        print(f"Contato '{nome_deletar}' deletado com sucesso!")
    else:
        print("Índice inválido.")

contato = {}
contato_favorito = {}

while True:
    print("\nMeus Contatos")
    print("1. Adicionar Contato")
    print("2. Ver Contatos")
    print("3. Atualizar Contato")
    print("4. Adicionar Contatos Favoritos")
    print("5. Ver Contatos Favoritos")
    print("6. Remover Contatos Favoritos")
    print("7. Deletar Contato")
    print("8. Sair")

    escolha = input("Escolha uma opção(1-8): ")
    if escolha == '1':
        adicionar_contato('', '', '', contato)
    elif escolha == '2':
        ver_contatos(contato, 0, '', '')
    elif escolha == '3':
        ver_contatos(contato, 0, '', '')
        indice = int(input("Digite o índice do contato que deseja atualizar: "))
        atualizar_contato(indice, contato)
    elif escolha == '4':
        ver_contatos(contato, 0, '', '')
        indice = int(input("Digite o índice do contato que deseja adicionar aos favoritos: "))
        adicionar_favorito(indice, contato, contato_favorito)
    elif escolha == '5':
        ver_favoritos(contato_favorito, 0, '', '')
    elif escolha == '6':
        ver_favoritos(contato_favorito, 0, '', '')
        indice = int(input("Digite o índice do contato favorito que deseja remover: "))
        remover_favorito(indice, contato_favorito)
    elif escolha == '7':
        ver_contatos(contato, 0, '', '')
        indice = int(input("Digite o índice do contato que deseja deletar: "))
        deletar_contato(indice, contato)
    elif escolha == '8':
        break

print("\nObrigado por usar o Gerenciador de Contatos!") 