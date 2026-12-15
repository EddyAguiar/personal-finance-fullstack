import sqlite3

conexao = sqlite3.connect("financas.db")
cursor = conexao.cursor()

# 1) SUM + WHERE: total de receitas e de despesas
cursor.execute(
    "SELECT COALESCE(SUM(valor), 0) FROM lancamentos WHERE tipo = 'receita'"
)
total_receitas = cursor.fetchone()[0]

cursor.execute(
    "SELECT COALESCE(SUM(valor), 0) FROM lancamentos WHERE tipo = 'despesa'"
)
total_despesas = cursor.fetchone()[0]

print("--- Resumo geral ---")
print(f"Receitas: R$ {total_receitas:.2f}")
print(f"Despesas: R$ {total_despesas:.2f}")
print(f"Saldo (calculado no Python): R$ {total_receitas - total_despesas:.2f}")

# 2) Saldo calculado direto no banco com CASE
cursor.execute(
    """SELECT ROUND(
           SUM(CASE WHEN tipo = 'receita' THEN valor ELSE -valor END), 2
       ) FROM lancamentos"""
)
saldo = cursor.fetchone()[0]
print(f"Saldo (calculado no SQL):    R$ {saldo:.2f}")

# 3) GROUP BY: total e quantidade por tipo
print("\n--- Totais por tipo ---")
for tipo, total, qtd in cursor.execute(
    """SELECT tipo, ROUND(SUM(valor), 2), COUNT(*)
       FROM lancamentos
       GROUP BY tipo"""
):
    print(f"{tipo:8} | R$ {total:9.2f} | {qtd} lançamentos")

# 4) JOIN + GROUP BY: despesas por categoria
print("\n--- Despesas por categoria ---")
for nome, total in cursor.execute(
    """SELECT c.nome, ROUND(SUM(l.valor), 2) AS total
       FROM lancamentos l
       JOIN categorias c ON c.id = l.categoria_id
       WHERE l.tipo = 'despesa'
       GROUP BY c.nome
       ORDER BY total DESC"""
):
    print(f"{nome:12} | R$ {total:9.2f}")

conexao.close()