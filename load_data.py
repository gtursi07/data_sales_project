import sqlite3

def inserir_venda(produto, preco, quantidade, data):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO vendas (produto, preco, quantidade, data) VALUES (?, ?, ?, ?)",
        (produto, preco, quantidade, data)
    )
    conn.commit()
    conn.close()
   
if __name__ == "__main__":
    inserir_venda("mouse", 50, 2, "2026-03-01")
    inserir_venda("teclado", 120, 1, "2026-03-02")
    inserir_venda("monitor", 900, 1, "2026-03-02")
    inserir_venda("SSD", 350, 6, "2026-08-02")
    inserir_venda("HD", 120, 3, "2026-03-07")
    inserir_venda("fone", 1200, 2, "2026-09-02")
    inserir_venda("microfone", 300, 7, "2026-03-03") 