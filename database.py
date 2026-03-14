import sqlite3

def criar_banco():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produto TEXT,
        preco REAL,
        quantidade INTEGER,
        data TEXT
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    criar_banco()
    print("Banco criado com sucesso!")