import sqlite3

conexao = sqlite3.connect("empresa.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS funcionarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    cargo TEXT,
    salario REAL
)
""")

funcionarios = []

def atualizar_lista():
    """Atualiza a lista com dados do banco"""
    funcionarios.clear()
    cursor.execute("SELECT * FROM funcionarios")
    for f in cursor.fetchall():
        funcionarios.append({
            "id": f[0],
            "nome": f[1],
            "cargo": f[2],
            "salario": f[3]
        })

def cadastrar_funcionario():
    nome = input("Nome: ")
    cargo = input("Cargo: ")
    salario = float(input("Salário: "))
    cursor.execute("INSERT INTO funcionarios (nome, cargo, salario) VALUES (?, ?, ?)",
                   (nome, cargo, salario))
    conexao.commit()
    atualizar_lista()
    print(" Funcionário cadastrado!\n")

def listar_funcionarios():
    atualizar_lista()
    if not funcionarios:
        print("\nNenhum funcionário cadastrado.\n")
        return

    print("\n=== FUNCIONÁRIOS ===")
    for f in funcionarios:
        print(f"ID: {f['id']} | Nome: {f['nome']} | Cargo: {f['cargo']} | Salário: R$ {f['salario']:.2f}")
    print("====================\n")

def buscar_por_nome():
    atualizar_lista()
    nome_busca = input("Digite o nome para buscar: ")

    encontrados = [f for f in funcionarios if nome_busca.lower() in f['nome'].lower()]

    if not encontrados:
        print("\nNenhum funcionário encontrado.\n")
        return

    print("\n=== RESULTADO DA BUSCA ===")
    for f in encontrados:
        print(f"ID: {f['id']} | Nome: {f['nome']} | Cargo: {f['cargo']} | Salário: R$ {f['salario']:.2f}")
    print("==========================\n")

def calcular_media_salarial():
    atualizar_lista()
    if not funcionarios:
        print("\nNão há funcionários cadastrados.\n")
        return

    media = sum(f['salario'] for f in funcionarios) / len(funcionarios)
    print(f"\nMédia Salarial: R$ {media:.2f}\n")

while True:
    print("=== MENU ===")
    print("1 - Cadastrar funcionário")
    print("2 - Listar funcionários")
    print("3 - Buscar funcionário por nome")
    print("4 - Calcular média salarial")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_funcionario()
    elif opcao == "2":
        listar_funcionarios()
    elif opcao == "3":
        buscar_por_nome()
    elif opcao == "4":
        calcular_media_salarial()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida!\n")

conexao.close()