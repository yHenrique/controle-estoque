# Henrique Yonamine

def cadastrar_produto(codigo, nome, preco, quantidade):
    estoque.append({'codigo':codigo, 'nome':nome, 'preco':preco, 'quantidade':quantidade})
    print(f"\n\tCódigo : {codigo}")
    print(f"\tNome : {nome}")
    print(f"\tPreço : {preco:.2f}")
    print(f"\tQuantidade : {quantidade}")
    print('\nProduto adicionado com sucesso!\n')

def calcular_total():
    total = 0
    for item in estoque:
        total += item['quantidade']
    return total

def mostrar_estoque():
    print('\n#####PRODUTOS EM ESTOQUE#####')

    for item in estoque:
        print(f"\tCódigo : {item['codigo']}")
        print(f"\tNome : {item['nome']}")
        print(f"\tPreço : R${item['preco']:.2f}")
        print(f"\tQuantidade : {item['quantidade']}\n")

def remover_produto(codigo):
    for i in range(len(estoque)):
        item = estoque[i]
        if item['codigo'] == codigo:
            produto_removido = estoque.pop(i)
            print(f"\nCódigo : {produto_removido['codigo']}")
            print(f"Nome : {produto_removido['nome']}")
            print(f"Preço : R${produto_removido['preco']}")
            print(f"Quantidade : {produto_removido['quantidade']}\n")
            return True
    return False

def verificar_produto(info, valor):
    for i in range(len(estoque)):
        item = estoque[i]
        if item[info] == valor:
            print(f'Esse {info} já existe no estoque.')
            return True
    return False

def menu():
    while True:
        try:
            opcao_escolhida = int(input('Escolha uma das seguintes opções: \n1- Cadastrar um Produto \n2- Calcular o Total de Produtos em Estoque \n3- Mostrar Estoque \n4- Remover um Produto \n5- Sair\n-> '))
            break
        except ValueError:
            print('\nInsira um valor válido.\n')

    while opcao_escolhida != 5:
        if opcao_escolhida == 1:
            print('\n#####CADASTRO DE PRODUTO#####')

            while True:
                try:
                    codigo = int(input('Insira o código do produto: '))
                    while codigo < 0 or verificar_produto('codigo', codigo):
                        codigo = int(input('Insira um código válido: '))
                    break
                except ValueError:
                    print('Insira um código válido.')

            nome = input('Insira o nome do produto: ').capitalize()
            while not nome.isalpha() or verificar_produto('nome', nome):
                nome = input('Nome inválido! Insira o nome do produto novamente: ').capitalize()

            while True:
                try:
                    preco = float(input('Insira o preço do produto: '))
                    while preco < 0:
                        preco = float(input('Insira um preço válido: '))
                    break
                except ValueError:
                    print('Insira um preço válido.')

            while True:
                try:
                    quantidade = int(input('Insira a quantidade disponível em estoque: '))
                    while quantidade < 0:
                        quantidade = int(input('Insira uma quantidade válida: '))
                    break
                except ValueError:
                    print('Insira uma quantidade válida.')

            cadastrar_produto(codigo, nome, preco, quantidade)

        elif opcao_escolhida == 2:
            print('\n#####TOTAL DE PRODUTOS EM ESTOQUE#####')
            print(f'{calcular_total()} itens')
            print()

        elif opcao_escolhida == 3:
            mostrar_estoque()

        elif opcao_escolhida == 4:
            print('\n#####REMOVER PRODUTO#####')

            while True:
                try:
                    codigo = int(input('Insira o código do produto que deseja remover:\n-> '))
                    break
                except ValueError:
                    print('Código inválido.')

            if remover_produto(codigo):
                print('Produto removido com sucesso!\n')
            else:
                print('\nProduto não encontrado, tente novamente.\n')

        else:
            print('\nOpção inválida!\n')

        while True:
            try:
                opcao_escolhida = int(input('Escolha uma das seguintes opções: \n1- Cadastrar um Produto \n2- Calcular o Total de Produtos em Estoque \n3- Mostrar Estoque \n4- Remover um Produto \n5- Sair\n-> '))
                break
            except ValueError:
                print('\nInsira um valor válido.\n')

    print('\nSistema desligando...')

estoque = [{'codigo':12345, 'nome':'Mouse', 'preco':100.00, 'quantidade':5}, {'codigo':67890, 'nome':'Teclado', 'preco':200.00, 'quantidade':3}]
print('\nBem-vindo ao Sistema de Controle de Estoque!')
mostrar_estoque()
menu()