# Lista principal do sistema.
# Cada produto é representado por um dicionário com as chaves:
# id, nome, categoria, preco e estoque.
produtos = [
    {
        "id": 1,
        "nome": "Notebook",
        "categoria": "Informática",
        "preco": 3500.00,
        "estoque": 5
    },
    {
        "id": 2,
        "nome": "Mouse sem fio",
        "categoria": "Informática",
        "preco": 89.90,
        "estoque": 15
    },
    {
        "id": 3,
        "nome": "Teclado Mecânico",
        "categoria": "Informática",
        "preco": 249.90,
        "estoque": 8
    },
    {
        "id": 4,
        "nome": "Monitor 24 polegadas",
        "categoria": "Informática",
        "preco": 899.90,
        "estoque": 10
    },
    {
        "id": 5,
        "nome": "Headset Gamer",
        "categoria": "Acessórios",
        "preco": 199.90,
        "estoque": 12
    }
]

# Função responsável por cadastrar um novo produto na lista "produtos".
def cadastrarProduto():
    print("Preencha as informações do novo produto:")
    
    # --- ID ---
    # O while True mantém a pergunta repetindo até o usuário digitar um ID válido.
    while True:
        try:
            # strip() remove espaços antes e depois do texto digitado.
            id = input("ID:").strip()

            # Validação: não permite campo vazio.
            if id == "":
                raise ValueError("O campo ID não pode estar vazio")

            # Validação: isdigit() verifica se o texto possui apenas números.
            if not id.isdigit():
                raise ValueError("O ID deve ser um número inteiro")

            # Depois de validar que é número, converte de texto para inteiro.
            id = int(id)

            # Validação: impede ID negativo.
            if id < 0:
                raise ValueError("O ID não pode ser negativo")

            # Percorre a lista para verificar se já existe produto com o mesmo ID.
            for produto in produtos:
                if produto["id"] == id:
                    raise ValueError("Este ID já existe")

            # Se chegou até aqui, o ID é válido e o loop pode parar.
            break
        except ValueError as erro:
            # Captura os erros de validação e mostra a mensagem ao usuário.
            print(f"Erro: {erro}. Tente Novamente")
            

    # --- NOME ---
    # Repete até o usuário informar um nome válido.
    while True:
        try:
            nome = input("Nome:").strip()

            # Validação: nome não pode ficar vazio.
            if nome == "":
                raise ValueError("O campo nome não pode estar vazio")

            # Validação: nome não pode ser formado apenas por números.
            if nome.isdigit():
                raise ValueError("O nome não pode ser composto apenas por números")

            # Nome válido, encerra o loop.
            break  
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")

    # --- CATEGORIA ---
    # Repete até o usuário informar uma categoria válida.
    while True:
        try:
            categoria = input("Categoria:").strip()

            # Validação: categoria não pode ficar vazia.
            if categoria == "":
                raise ValueError("O campo categoria não pode estar vazio")

            # Validação: categoria não pode conter somente números.
            if categoria.isdigit():
                raise ValueError("A categoria não pode ser composta apenas por números")

            # Categoria válida, encerra o loop.
            break  
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")
    
    # --- PREÇO ---
    # Repete até o usuário informar um preço válido.
    while True:
        try:
            preco = input("Preço:").strip()

            # Validação: preço não pode ficar vazio.
            if preco == "":
                raise ValueError("O campo preço não pode estar vazio")

            # Permite que o usuário digite vírgula ou ponto como separador decimal.
            preco = preco.replace(",", ".")

            # Validação: permite apenas um ponto decimal no número.
            if not preco.replace(".", "", 1).isdigit():
                raise ValueError("O preço deve ser um número")

            # Converte o preço de texto para número decimal.
            preco = float(preco)

            # Validação: preço precisa ser maior que zero.
            if preco <= 0:
                raise ValueError("O preço deve ser maior que zero")

            # Preço válido, encerra o loop.
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")

    # --- ESTOQUE ---
    # Repete até o usuário informar uma quantidade válida.
    while True:
        try:
            estoque = input("Estoque:").strip()

            # Validação: estoque não pode ficar vazio.
            if estoque == "":
                raise ValueError("O campo estoque não pode estar vazio")

            # Validação: estoque deve ser número inteiro.
            if not estoque.isdigit():
                raise ValueError("O estoque deve ser um número inteiro")

            # Converte de texto para inteiro.
            estoque = int(estoque)

            # Validação: estoque precisa ser maior que zero.
            if estoque <= 0:
                raise ValueError("O estoque deve ser maior que zero")

            # Estoque válido, encerra o loop.
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")
    
    # Monta um novo dicionário com os dados já validados.
    novoProduto = {
        "id" : id,
        "nome" : nome,
        "categoria" : categoria,
        "preco" : preco,
        "estoque" : estoque
    }

    # Adiciona o novo produto ao final da lista.
    produtos.append(novoProduto)
    print("Novo produto registrado com sucesso!")

# Função responsável por mostrar todos os produtos cadastrados.
def listarProdutos():
    try:
        # Validação: se a lista estiver vazia, mostra uma mensagem de erro.
        if len(produtos) == 0:
            raise ValueError("Não há nenhum produto registrado")
    except ValueError as erro:
        print(erro)
        

    # Percorre todos os produtos da lista e imprime seus dados.
    for produto in produtos:
        print("\nID:", produto["id"])
        print("Nome:", produto["nome"])
        print("Categoria:", produto["categoria"])
        print("Preço:", produto["preco"])
        print("Qtd em estoque:", produto["estoque"])

# Função responsável por procurar um produto pelo ID e mostrar seus dados.
def consultarProduto():
    # Variável de controle usada para saber se o produto foi encontrado.
    encontrado = False

    # Repete até o usuário informar um ID válido.
    while True:
        try:
            IdProduto = input("Digite o ID do produto: ").strip()

            # Validação: campo de busca não pode estar vazio.
            if IdProduto == "":
                raise ValueError("Campo de pesquisa não pode estar vazio")

            # Validação: ID deve conter apenas números.
            if not IdProduto.isdigit():
                raise ValueError("O ID é composto apenas por números")

            # Converte o ID para inteiro para comparar com os IDs da lista.
            IdProduto = int(IdProduto)

            # ID válido, encerra o loop.
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente")
    
    # Percorre a lista procurando um produto com o ID informado.
    for produto in produtos: 
        if produto["id"] == IdProduto:
            # Marca que encontrou o produto.
            encontrado = True
            print("Produto encontrado!")
            print("\nID:", produto["id"])
            print("Nome:", produto["nome"])
            print("Categoria:", produto["categoria"])
            print("Preço:", produto["preco"])
            print("Qtd em estoque:", produto["estoque"])

            # Interrompe o for porque o produto já foi encontrado.
            break

    # Se o for terminou sem encontrar, avisa o usuário.
    if not encontrado:
        print("Produto não encontrado.")

# Função responsável por alterar uma informação de um produto existente.
def alterarProduto():
    # Variável de controle usada para saber se o produto existe.
    encontrado = False

    # Repete até o usuário informar um ID válido.
    while True:
        try:
            IdProduto = input("Digite o ID do produto que deseja alterar: ").strip()

            # Validação: campo não pode estar vazio.
            if IdProduto == "":
                raise ValueError("Campo de pesquisa não pode estar vazio")

            # Validação: ID deve ser numérico.
            if not IdProduto.isdigit():
                raise ValueError("O ID é composto apenas por números")

            # Converte de texto para inteiro.
            IdProduto = int(IdProduto)

            # ID válido, encerra o loop.
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente")
    
    # Procura o produto que tem o ID informado.
    for produto in produtos: 
        if produto["id"] == IdProduto:
            encontrado = True

            # Mostra o menu de alteração apenas se o produto foi encontrado.
            if encontrado == True:
                print("\nQual informação deseja alterar? (O ID é permanente)")
                print("1. Nome")
                print("2. Categoria")
                print("3. Preço")
                print("4. Estoque")
                print("5. Cancelar alteração")

            # Repete até o usuário escolher uma opção válida de 1 a 5.
            while True:
                try:
                    opcao = int(input("Escolha uma opção: "))

                    # Validação: impede opções fora do menu.
                    if opcao < 1 or opcao > 5:
                        raise ValueError

                    # Opção válida, encerra o loop.
                    break
                except ValueError:
                    print("Erro: Digite uma opção válida (1 a 5).")

            # match escolhe qual alteração será feita de acordo com a opção digitada.
            while True:
                match opcao:
                    case 1:
                        # Altera o nome do produto.
                        # O loop repete até o novo nome ser válido.
                        while True:
                            try:    
                                novoNome = input("\nNovo nome: ").strip()

                                # Validação: nome não pode estar vazio.
                                if novoNome == "":
                                    raise ValueError("O novo nome não pode ser vazio")

                                # Validação: nome não pode ser só número.
                                if novoNome.isdigit():
                                    raise ValueError("O novo nome não pode ser composto apenas por números")

                                # Nome válido, encerra o loop interno.
                                break
                            except ValueError as erro:
                                print(f"Erro: {erro}. Tente novamente.")

                        # Só altera o produto depois que o valor passou nas validações.
                        produto["nome"] = novoNome
                        print("Alteração feita com sucesso!")
                        break
                    case 2:
                        # Altera a categoria do produto.
                        # O loop repete até a nova categoria ser válida.
                        while True:
                            try:
                                novaCategoria = input("\nNova categoria: ").strip()

                                # Validação: categoria não pode estar vazia.
                                if novaCategoria == "":
                                    raise ValueError("A nova categoria não pode ser vazia")

                                # Validação: categoria não pode ser composta apenas por números.
                                if novaCategoria.isdigit():
                                    raise ValueError("A nova categoria não pode ser composta apenas por números")

                                # Categoria válida, encerra o loop interno.
                                break
                            except ValueError as erro:
                                print(f"Erro: {erro}. Tente novamente.")

                        # Só altera depois que o valor está validado.
                        produto["categoria"] = novaCategoria
                        print("Alteração feita com sucesso!")
                        break
                    case 3:
                        # Altera o preço do produto.
                        # O loop repete até o novo preço ser válido.
                        while True:
                            try:
                                novoPreco = input("\nNovo preço: ").strip()

                                # Validação: preço não pode estar vazio.
                                if novoPreco == "":
                                    raise ValueError("O novo preço não pode estar vazio")

                                # Permite vírgula como separador decimal.
                                novoPreco = novoPreco.replace(",", ".")

                                # Validação: garante que seja número.
                                if not novoPreco.replace(".", "", 1).isdigit():
                                    raise ValueError("O novo preço deve ser um número")

                                # Converte para número decimal.
                                novoPreco = float(novoPreco)

                                # Validação: preço precisa ser maior que zero.
                                if novoPreco <= 0:
                                    raise ValueError("O novo preço deve ser maior que zero")

                                # Preço válido, encerra o loop interno.
                                break
                            except ValueError as erro:
                                print(f"Erro: {erro}. Tente novamente.")

                        # Atualiza o preço depois das validações.
                        produto["preco"] = novoPreco
                        print("Alteração feita com sucesso!")
                        break
                    case 4:
                        # Altera o estoque do produto.
                        # O loop repete até o novo estoque ser válido.
                        while True:
                            try:
                                novoEstoque = input("\nNovo estoque: ").strip()

                                # Validação: estoque não pode estar vazio.
                                if novoEstoque == "":
                                    raise ValueError("O campo estoque não pode estar vazio")

                                # Validação: estoque deve ser número inteiro.
                                if not novoEstoque.isdigit():
                                    raise ValueError("O estoque deve ser um número inteiro")

                                # Converte para inteiro.
                                novoEstoque = int(novoEstoque)

                                # Validação: estoque precisa ser maior que zero.
                                if novoEstoque <= 0:
                                    raise ValueError("O estoque deve ser maior que zero")

                                # Estoque válido, encerra o loop interno.
                                break
                            except ValueError as erro:
                                print(f"Erro: {erro}. Tente novamente.")

                        # Atualiza o estoque depois das validações.
                        produto["estoque"] = novoEstoque
                        print("Alteração feita com sucesso!")
                        break
                    case 5:
                        # Cancela a alteração sem mudar nada no produto.
                        print("Cancelando...")
                        break
                    case _:
                        # Segurança extra caso alguma opção inválida chegue até o match.
                        print("Erro: Opção inválida")

                # Encerra o while do match depois de executar a opção escolhida.
                break

    # Se nenhum produto tiver o ID informado, mostra mensagem de erro.
    if not encontrado:
        print("Produto não encontrado.")
    

# Função responsável por excluir um produto existente.
def excluirProduto():
    # Variável de controle usada para saber se o produto existe.
    encontrado = False

    # Repete até o usuário informar um ID válido.
    while True:
        try:
            IdProduto = input("Digite o ID do produto que deseja excluir: ").strip()

            # Validação: campo não pode estar vazio.
            if IdProduto == "":
                raise ValueError("Campo de pesquisa não pode estar vazio")

            # Validação: ID deve ser formado apenas por números.
            if not IdProduto.isdigit():
                raise ValueError("O ID é composto apenas por números")

            # Converte de texto para inteiro.
            IdProduto = int(IdProduto)

            # ID válido, encerra o loop.
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente")
    
    # Percorre a lista procurando o produto com o ID informado.
    for produto in produtos: 
        if produto["id"] == IdProduto:
            encontrado = True

            # Mostra os dados antes de excluir para o usuário confirmar.
            print("Produto encontrado!")
            print("\nID:", produto["id"])
            print("Nome:", produto["nome"])
            print("Categoria:", produto["categoria"])
            print("Preço:", produto["preco"])
            print("Qtd em estoque:", produto["estoque"])

            try:
                # upper() transforma a resposta em maiúscula.
                # Assim, "sim", "Sim" e "SIM" viram "SIM".
                confirmacao = input("\nDigite (SIM) para confirmar a exclusão do produto: ").strip().upper()

                # Validação: confirmação não pode ficar vazia.
                if confirmacao == "":
                    raise ValueError("A confirmação está vazia")

                # Validação: evita uma confirmação composta apenas por números.
                if confirmacao.isdigit():
                    raise ValueError("Confirmação inválida")

                # Validação: só permite excluir se o usuário digitar exatamente SIM.
                if confirmacao != "SIM":
                    raise ValueError("Confirmação inválida")
            except ValueError as erro:
                print(f"Erro: {erro}. Tente novamente")

                # Interrompe a exclusão se a confirmação for inválida.
                break

            # Se o usuário confirmou, remove da lista o produto encontrado no for.
            if confirmacao == "SIM":
                produtos.remove(produto)
                print("Produto excluído com sucesso!")

                # Interrompe o for depois de remover o produto.
                break

    # Se o produto não foi encontrado, mostra mensagem ao usuário.
    if not encontrado:
        print("Produto não encontrado.")

# Loop principal do programa.
# Ele mantém o sistema rodando até o usuário escolher a opção 6.
while True: 

    # Exibe o menu principal.
    print("\n========================================") 
    print("          SISTEMA DE PRODUTOS") 
    print("========================================") 
    print("1 - Cadastrar produto") 
    print("2 - Listar produtos") 
    print("3 - Consultar produto") 
    print("4 - Alterar produto") 
    print("5 - Excluir produto") 
    print("6 - Sair") 
    print("========================================") 

    try: 
        # Lê a opção do usuário e tenta converter para inteiro.
        opcao = int(input("Escolha uma opção: ")) 
    except ValueError:
        # Se o usuário digitar texto ou deixar inválido para int(), mostra erro.
        print("Erro: Digite uma opção válida (1 a 6).")

        # continue volta para o início do while principal e mostra o menu de novo.
        continue
    
    # match funciona como um menu de escolhas.
    # Cada case chama uma função diferente do sistema.
    match opcao:
        case 1:
            # Chama a função de cadastro.
            cadastrarProduto()
        case 2:
            # Chama a função de listagem.
            listarProdutos()
        case 3:
            # Chama a função de consulta por ID.
            consultarProduto()
        case 4:
            # Chama a função de alteração.
            alterarProduto()
        case 5:
            # Chama a função de exclusão.
            excluirProduto()
        case 6:
            # Encerra o programa.
            print("Saindo...")
            break
        case _:
            # Trata números fora das opções disponíveis.
            print("Digite uma opção válida")
