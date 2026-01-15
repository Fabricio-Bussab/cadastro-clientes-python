from lista_clientes import listar_clientes

from cadastro import cadastrar_cliente


def mostrar_menu():
    print("\n=== MENU PRINCIPAL ===")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("0 - Sair")


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_cliente()
    elif opcao == "2":
        listar_clientes()
    elif opcao == "0":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")