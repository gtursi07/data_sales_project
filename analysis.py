import sqlite3
import pandas as pd

def analisar_dados():

    conn = sqlite3.connect("database.db")

    df = pd.read_sql_query("SELECT * FROM vendas", conn)

    faturamento_total = (df["preco"] * df["quantidade"]).sum()

    produto_mais_vendido = (
        df.groupby("produto")["quantidade"]
        .sum()
        .idxmax()
    )

    conn.close()

    return {
        "faturamento_total": float(faturamento_total),
        "produto_mais_vendido": produto_mais_vendido
    }

def top_produtos():
    conn = sqlite3.connect("database.db")
    
    df = pd.read_sql_query("SELECT * FROM vendas", conn)

    resultado = (
        df.groupby("produto")["quantidade"]
        .sum()
        .sort_values(ascending=False)
    )
    
    conn.close()
    return resultado.to_dict()

def vendas_por_dia():
    conn = sqlite3.connect("database.db")
    
    df = pd.read_sql_query("SELECT * FROM vendas", conn)
    
    df["faturamento"] = df["preco"] * df["quantidade"]
    
    resultado = (
        df.groupby("data")["faturamento"]
        .sum()
        .to_dict()
    )
    conn.close()
    return resultado

def produto_mais_lucrativo():
    conn = sqlite3.connect("database.db")
    
    df = pd.read_sql_query("SELECT * FROM vendas", conn)
    
    df["faturamento"] = df["preco"] * df["quantidade"]
    
    resultado = (
        df.groupby("produto")["faturamento"]
        .sum()
        .idxmax()
    )

    conn.close()

    return resultado