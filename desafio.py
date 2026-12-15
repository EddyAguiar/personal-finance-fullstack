import sqlite3

conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()

# Desafio 1: total gasto (despesas) na categoria "Alimentação"
consulta_1 = """
    ...
"""

# Desafio 2: descrição e valor da MAIOR receita
consulta_2 = """
    ...
"""

# Desafio 3: descrição, data e valor dos lançamentos entre
# 2026-12-08 e 2026-12-11, em ordem de data
consulta_3 = """
    ...
"""

for numero, consulta in enumerate([consulta_1, consulta_2, consulta_3], start=1):
    cursor.execute(consulta)
    print(f"Desafio {numero}:", cursor.fetchall())

conexao.close()