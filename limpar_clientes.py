from database import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("DELETE FROM clientes")

conexao.commit()
conexao.close()

print("Todos os clientes foram removidos.")