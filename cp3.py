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

def cadastrarProduto():
    print("Preencha as informações do novo produto:")
    
    # --- ID ---
    while True:
        try:
            id = input("ID:").strip()
            if id == "":
                raise ValueError("O campo ID não pode estar vazio")
            if not id.isdigit():
                raise ValueError("O ID deve ser um número inteiro")
            id = int(id)
            if id < 0:
                raise ValueError("O ID não pode ser negativo")
            for produto in produtos:
                if produto["id"] == id:
                    raise ValueError("Este ID já existe")
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente Novamente")
            

    # --- NOME ---
    while True:
        try:
            nome = input("Nome:").strip()
            if nome == "":
                raise ValueError("O campo nome não pode estar vazio")
            if nome.isdigit():
                raise ValueError("O nome não pode ser composto apenas por números")
            break  
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")

    # --- CATEGORIA ---
    while True:
        try:
            categoria = input("Categoria:").strip()
            if categoria == "":
                raise ValueError("O campo categoria não pode estar vazio")
            if categoria.isdigit():
                raise ValueError("A categoria não pode ser composta apenas por números")
            break  
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")
    
    # --- PREÇO ---
    while True:
        try:
            preco = input("Preço:").strip()
            if preco == "":
                raise ValueError("O campo preço não pode estar vazio")
            preco = preco.replace(",", ".")
            if not preco.replace(".", "", 1).isdigit():
                raise ValueError("O preço deve ser um número")
            preco = float(preco)
            if preco <= 0:
                raise ValueError("O preço deve ser maior que zero")
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")

    # --- QUANTIDADE ---
    while True:
        try:
            estoque = input("Estoque:").strip()
            if estoque == "":
                raise ValueError("O campo estoque não pode estar vazio")
            if not estoque.isdigit():
                raise ValueError("O estoque deve ser um número inteiro")
            estoque = int(estoque)
            if estoque <= 0:
                raise ValueError("O estoque deve ser maior que zero")
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente.")
    
    #Adicionando novo produto a lista
    novoProduto = {
        "id" : id,
        "nome" : nome,
        "categoria" : categoria,
        "preco" : preco,
        "estoque" : estoque
    }

    produtos.append(novoProduto)
    print("Novo produto registrado com sucesso!")

def listarProdutos():
    try:
        if len(produtos) == 0:
            raise ValueError("Não há nenhum produto registrado")
    except ValueError as erro:
        print(erro)
    for produto in produtos:
        print("\nID:", produto["id"])
        print("Nome:", produto["nome"])
        print("Categoria:", produto["categoria"])
        print("Preço:", produto["preco"])
        print("Qtd em estoque:", produto["estoque"])

def consultarProduto():
    encontrado = False
    while True:
        try:
            IdProduto = input("Digite o ID do produto: ").strip()
            if IdProduto == "":
                raise ValueError("Campo de pesquisa não pode estar vazio")
            if not IdProduto.isdigit():
                raise ValueError("O ID é composto apenas por números")
            IdProduto = int(IdProduto)
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente")
    
    for produto in produtos: 
        if produto["id"] == IdProduto:
            encontrado = True
            print("Produto encontrado!")
            print("\nID:", produto["id"])
            print("Nome:", produto["nome"])
            print("Categoria:", produto["categoria"])
            print("Preço:", produto["preco"])
            print("Qtd em estoque:", produto["estoque"])
            break
    if not encontrado:
        print("Produto não encontrado.")

def alterarProduto():
    encontrado = False
    while True:
        try:
            IdProduto = input("Digite o ID do produto que deseja alterar: ").strip()
            if IdProduto == "":
                raise ValueError("Campo de pesquisa não pode estar vazio")
            if not IdProduto.isdigit():
                raise ValueError("O ID é composto apenas por números")
            IdProduto = int(IdProduto)
            break
        except ValueError as erro:
            print(f"Erro: {erro}. Tente novamente")
    
    for produto in produtos: 
        if produto["id"] == IdProduto:
            encontrado = True
            if encontrado == True:
                print("\nQual informação deseja alterar? (O ID é permanente)")
                print("1. Nome")
                print("2. Categoria")
                print("3. Preço")
                print("4. Estoque")
                print("5. Cancelar alteração")

            while True:
                try:
                    opcao = int(input("Escolha uma opção: "))
                except ValueError:
                    print("Erro: Digite uma opção válida (1 a 5).")
                break

            while True:
                match opcao:
                    case 1:
                        try:    
                            novoNome = input("\nNovo nome: ").strip()
                            if novoNome == "":
                                raise ValueError("O novo nome não pode ser vazio")
                            if novoNome.isdigit():
                                raise ValueError("O novo nome não pode ser composto apenas por números")
                        except ValueError as erro:
                            print(f"Erro: {erro}. Tente novamente.")
                        produto["nome"] = novoNome
                        print("Alteração feita com sucesso!")
                        break
                    case 2:
                        try:
                            novaCategoria = input("\nNova categoria: ").strip()
                            if novaCategoria == "":
                                raise ValueError("A nova categoria não pode ser vazia")
                            if novaCategoria.isdigit():
                                raise ValueError("A nova categoria não pode ser composta apenas por números")
                        except ValueError as erro:
                            print(f"Erro: {erro}. Tente novamente.")
                        produto["categoria"] = novaCategoria
                        print("Alteração feita com sucesso!")
                        break
## VOLTAR DESSA PARTE, FAZER OS PRÓXIMOS CASES PARA ALTERAR PREÇO E ESTOQUE !!!!!!!!!!!!!!!!!!!!!!!!!
                    case 5:
                        print("Cancelando...")
                        break
                    case _:
                        print("Erro: Opção inválida")
                break
        if not encontrado:
            print("Produto não encontrado.")
    

while True: 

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
        opcao = int(input("Escolha uma opção: ")) 
    except ValueError:
        print("Erro: Digite uma opção válida (1 a 6).")
        continue
    
    match opcao:
        case 1:
            cadastrarProduto()
        case 2:
            listarProdutos()
        case 3:
            consultarProduto()
        case 4:
            alterarProduto()
        case 6:
            print("Saindo...")
            break
        case _:
            print("Digite uma opção válida")
