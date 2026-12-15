import sqlite3

# Cria (ou abre) o arquivo do banco de dados
conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()

# Tabela de categorias
cursor.execute("""
    CREATE TABLE IF NOT EXISTS categorias (
        id   INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    )
""")

# Tabela de lançamentos (receitas e despesas)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS lancamentos (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao    TEXT NOT NULL,
        valor        REAL NOT NULL CHECK (valor > 0),
        tipo         TEXT NOT NULL CHECK (tipo IN ('receita', 'despesa')),
        data         TEXT NOT NULL,
        categoria_id INTEGER NOT NULL,
        FOREIGN KEY (categoria_id) REFERENCES categorias (id)
    )
""")

conexao.commit()

# Conferindo as tabelas criadas
cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
print("Tabelas no banco:", cursor.fetchall())

conexao.close()