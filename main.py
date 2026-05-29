import sqlite3

# Conectar ao banco de dados (ou criar, se não existir)
conn = sqlite3.connect('estoque.db')
cursor = conn.cursor()

# Criar a tabela de produtos (se não existir)
cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    descricao TEXT,
    quantidade INTEGER NOT NULL
)
''')
conn.commit()

# Funções do sistema

def cadastrar_produto():
    nome = input("Nome do produto: ")
    descricao = input("Descrição: ")
    quantidade = int(input("Quantidade: "))
    cursor.execute("INSERT INTO produtos (nome, descricao, quantidade) VALUES (?, ?, ?)", 
                   (nome, descricao, quantidade))
    conn.commit()
    print("Produto cadastrado com sucesso!")

def consultar_produtos():
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    print("\n=== Produtos Cadastrados ===")
    for p in produtos:
        print(f"ID: {p[0]}, Nome: {p[1]}, Descrição: {p[2]}, Quantidade: {p[3]}")
    print("============================\n")

def atualizar_quantidade():
    id_produto = int(input("ID do produto que deseja atualizar: "))
    nova_quantidade = int(input("Nova quantidade: "))
    cursor.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (nova_quantidade, id_produto))
    conn.commit()
    print("Quantidade atualizada com sucesso!")

def remover_produto():
    id_produto = int(input("ID do produto que deseja remover: "))
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
    conn.commit()
    print("Produto removido com sucesso!")

# Menu principal
while True:
    print("=== Gerenciamento de Estoque ===")
    print("1 - Cadastrar Produto")
    print("2 - Consultar Produtos")
    print("3 - Atualizar Quantidade")
    print("4 - Remover Produto")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        cadastrar_produto()
    elif opcao == '2':
        consultar_produtos()
    elif opcao == '3':
        atualizar_quantidade()
    elif opcao == '4':
        remover_produto()
    elif opcao == '0':
        print("Saindo...")
        conn.close()
        break
    else:
        print("Opção inválida!")
        # Fechar a conexão com o banco de dados
        conn.close()
