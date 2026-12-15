import sqlite3

conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()

# Limpa lançamentos antigos para o script poder rodar várias vezes
cursor.execute("DELETE FROM lancamentos")

# 1) INSERT das categorias (OR IGNORE evita erro se já existirem)
categorias = [
    ("Salário",),
    ("Freelance",),
    ("Alimentação",),
    ("Moradia",),
    ("Transporte",),
    ("Lazer",),
]
cursor.executemany(
    "INSERT OR IGNORE INTO categorias (nome) VALUES (?)", categorias
)

# 2) Descobre o id de cada categoria: {"Salário": 1, "Freelance": 2, ...}
cursor.execute("SELECT id, nome FROM categorias")
ids = {nome: id_ for id_, nome in cursor.fetchall()}

# 3) INSERT dos lançamentos
lancamentos = [
    ("Salário de dezembro", 5000.00, "receita", "2026-12-05", ids["Salário"]),
    ("Projeto freelance", 800.00, "receita", "2026-12-10", ids["Freelance"]),
    ("Supermercado", 450.75, "despesa", "2026-12-06", ids["Alimentação"]),
    ("Restaurante", 120.00, "despesa", "2026-12-08", ids["Alimentação"]),
    ("Aluguel", 1500.00, "despesa", "2026-12-05", ids["Moradia"]),
    ("Conta de luz", 180.90, "despesa", "2026-12-09", ids["Moradia"]),
    ("Uber", 95.50, "despesa", "2026-12-11", ids["Transporte"]),
    ("Cinema", 60.00, "despesa", "2026-12-12", ids["Lazer"]),
]
cursor.executemany(
    """INSERT INTO lancamentos (descricao, valor, tipo, data, categoria_id)
       VALUES (?, ?, ?, ?, ?)""",
    lancamentos,
)

# Salva as alterações no arquivo
conexao.commit()

# 4) SELECT: três consultas
print("\n--- Todos os lançamentos ---")
for linha in cursor.execute("SELECT * FROM lancamentos"):
    print(linha)

print("\n--- Só as despesas ---")
for linha in cursor.execute(
    "SELECT descricao, valor FROM lancamentos WHERE tipo = 'despesa'"
):
    print(linha)

print("\n--- Despesas da maior para a menor ---")
for linha in cursor.execute(
    """SELECT descricao, valor FROM lancamentos
       WHERE tipo = 'despesa' ORDER BY valor DESC"""
):
    print(linha)

conexao.close()