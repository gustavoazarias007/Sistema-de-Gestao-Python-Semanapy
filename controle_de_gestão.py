def ler_inteiro(mensagem):
    
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Erro: Por favor, digite um número inteiro válido.")


def ler_float(mensagem):
    
    while True:
        entrada = input(mensagem).replace(",", ".").strip()
        try:
            return float(entrada)
        except ValueError:
            print("Erro: Por favor, digite um valor numérico válido.")


# ================= FUNÇÕES DE CLIENTES =================

def cadastrar_cliente(clientes):
    print("\n--- Cadastrar Novo Cliente ---")
    nome = input("Nome completo: ").strip()
    if not nome:
        print("Erro: O nome não pode ficar vazio.")
        return

    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    novo_id = max(clientes.keys(), default=0) + 1
    clientes[novo_id] = {
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
    print(f"Cliente '{nome}' cadastrado com sucesso! (ID: {novo_id})")


def listar_clientes(clientes):
    print("\n--- Lista de Clientes ---")
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for id_cliente, dados in clientes.items():
        print(
            f"ID: {id_cliente} | Nome: {dados['nome']} | "
            f"Tel: {dados['telefone']} | E-mail: {dados['email']}"
        )


def alterar_cliente(clientes):
    print("\n--- Alterar Dados do Cliente ---")
    if not clientes:
        print("Nenhum cliente cadastrado para alterar.")
        return

    listar_clientes(clientes)
    id_cliente = ler_inteiro("\nDigite o ID do cliente que deseja alterar: ")

    if id_cliente not in clientes:
        print("Erro: Cliente não encontrado.")
        return

    cliente = clientes[id_cliente]
    print("Dica: Pressione ENTER para manter o valor atual.")

    novo_nome = input(f"Nome ({cliente['nome']}): ").strip()
    novo_tel = input(f"Telefone ({cliente['telefone']}): ").strip()
    novo_email = input(f"E-mail ({cliente['email']}): ").strip()

    if novo_nome:
        cliente["nome"] = novo_nome
    if novo_tel:
        cliente["telefone"] = novo_tel
    if novo_email:
        cliente["email"] = novo_email

    print("Dados do cliente atualizados com sucesso!")


# ================= FUNÇÕES DE ESTOQUE / PRODUTOS =================

def listar_estoque(produtos):
    print("\n--- Controle de Estoque ---")
    if not produtos:
        print("O estoque está vazio.")
        return

    valor_total_estoque = 0.0
    for id_prod, dados in produtos.items():
        subtotal = dados["quantidade"] * dados["preco"]
        valor_total_estoque += subtotal
        print(
            f"ID: {id_prod} | Produto: {dados['nome']} | "
            f"Qtd: {dados['quantidade']} | Valor Unit.: R$ {dados['preco']:.2f}"
        )

    print(f"\nValor total em estoque: R$ {valor_total_estoque:.2f}")


def adicionar_produto(produtos):
    print("\n--- Adicionar Produto ---")
    nome = input("Nome do produto: ").strip()
    if not nome:
        print("Erro: O nome do produto não pode ficar vazio.")
        return

    # Verifica se o produto já existe no estoque (ignorando maiúsculas/minúsculas)
    for id_prod, dados in produtos.items():
        if dados["nome"].lower() == nome.lower():
            print(f"Produto já cadastrado (Qtd atual: {dados['quantidade']}).")
            qtd_extra = ler_inteiro("Quantas unidades deseja adicionar ao estoque? ")
            if qtd_extra > 0:
                dados["quantidade"] += qtd_extra
                print(f"Estoque atualizado! Nova quantidade: {dados['quantidade']}")
            else:
                print("A quantidade adicionada deve ser maior que zero.")
            return

    # Caso seja um produto novo
    quantidade = ler_inteiro("Quantidade inicial: ")
    if quantidade < 0:
        print("Erro: A quantidade não pode ser negativa.")
        return

    preco = ler_float("Valor unitário (R$): ")
    if preco < 0:
        print("Erro: O valor não pode ser negativo.")
        return

    novo_id = max(produtos.keys(), default=0) + 1
    produtos[novo_id] = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    }
    print(f"Produto '{nome}' adicionado ao estoque! (ID: {novo_id})")


def retirar_produto(produtos):
    print("\n--- Retirar Produto ---")
    if not produtos:
        print("O estoque está vazio.")
        return

    listar_estoque(produtos)
    id_prod = ler_inteiro("\nDigite o ID do produto: ")

    if id_prod not in produtos:
        print("Erro: Produto não encontrado.")
        return

    produto = produtos[id_prod]
    print("\nO que deseja fazer?")
    print("1 - Retirar unidades do estoque (dar baixa)")
    print("2 - Excluir produto completamente do sistema")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        qtd_retirar = ler_inteiro(
            f"Quantas unidades de '{produto['nome']}' deseja retirar? "
        )
        if qtd_retirar <= 0:
            print("Erro: A quantidade deve ser maior que zero.")
        elif qtd_retirar > produto["quantidade"]:
            print(f"Erro: Estoque insuficiente (Disponível: {produto['quantidade']}).")
        else:
            produto["quantidade"] -= qtd_retirar
            print(f"Retirada realizada! Estoque restante: {produto['quantidade']}")
    elif opcao == "2":
        confirmacao = input(
            f"Tem certeza que deseja excluir '{produto['nome']}'? (s/n): "
        ).strip().lower()
        if confirmacao == "s":
            removido = produtos.pop(id_prod)
            print(f"Produto '{removido['nome']}' excluído do sistema.")
        else:
            print("Operação cancelada.")
    else:
        print("Opção inválida.")


def alterar_valor_produto(produtos):
    print("\n--- Alterar Valor do Produto ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    listar_estoque(produtos)
    id_prod = ler_inteiro("\nDigite o ID do produto que deseja alterar o valor: ")

    if id_prod not in produtos:
        print("Erro: Produto não encontrado.")
        return

    produto = produtos[id_prod]
    print(f"Valor atual de '{produto['nome']}': R$ {produto['preco']:.2f}")
    novo_valor = ler_float("Digite o novo valor unitário (R$): ")

    if novo_valor < 0:
        print("Erro: O valor não pode ser negativo.")
        return

    produto["preco"] = novo_valor
    print(f"Valor de '{produto['nome']}' atualizado para R$ {novo_valor:.2f}!")


# ================= MENU PRINCIPAL =================

def exibir_menu():
    print("\n" + "=" * 35)
    print("        SISTEMA DE GESTÃO")
    print("=" * 35)
    print("1. Cadastrar cliente")
    print("2. Listar clientes")
    print("3. Alterar cliente")
    print("4. Adicionar produto (ou repor estoque)")
    print("5. Retirar produto (baixa ou exclusão)")
    print("6. Alterar valor do produto")
    print("7. Consultar controle de estoque")
    print("0. Sair")
    print("=" * 35)


def main():
    clientes = {}
    produtos = {}

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cliente(clientes)
        elif opcao == "2":
            listar_clientes(clientes)
        elif opcao == "3":
            alterar_cliente(clientes)
        elif opcao == "4":
            adicionar_produto(produtos)
        elif opcao == "5":
            retirar_produto(produtos)
        elif opcao == "6":
            alterar_valor_produto(produtos)
        elif opcao == "7":
            listar_estoque(produtos)
        elif opcao == "0":
            print("Encerrando o sistema de gestão. Até logo!")
            break
        else:
            print("Opção inválida! Por favor, escolha uma opção do menu.")


if __name__ == "__main__":
    main()