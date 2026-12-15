from fastapi import FastAPI

app = FastAPI(title="Controle Financeiro Pessoal")


@app.get("/")
def home():
    return {"mensagem": "API de Controle Financeiro no ar!"}


@app.get("/resumo")
def resumo():
    receitas = 5000.00
    despesas = 3200.50
    saldo = receitas - despesas
    return {
        "receitas": receitas,
        "despesas": despesas,
        "saldo": saldo,
    }