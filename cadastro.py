from database import conectar


def cadastrar_cliente():
    nome = input("Nome do cliente: ")
    email = input("Email do cliente: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO clientes (nome, email) VALUES (?, ?)",
        (nome, email),
    )

    conexao.commit()
    conexao.close()

    print("Cliente cadastrado com sucesso!")