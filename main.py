from fastapi import FastAPI
from database import criar_banco
from analysis import (
    analisar_dados,
    top_produtos,
    vendas_por_dia,
    produto_mais_lucrativo
)

app = FastAPI()

criar_banco()

@app.get("/")
def home():
    return {"mensagem": "API analise de vendas"}

@app.get("/analytics")
def analytics():
    resultado =analisar_dados()
    
    return resultado

@app.get("/analytics")
def analytics():
    resultado =analisar_dados()
    
    return resultado

@app.get("/top-produtos")
def ranking_produtos():
    return top_produtos()


@app.get("/vendas-por-dia")
def vendas_dia():
    return vendas_por_dia()


@app.get("/produto-mais-lucrativo")
def produto_lucrativo():
    return {"produto": produto_mais_lucrativo()}