import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS clienti")
cursor.execute("DROP TABLE IF EXISTS prodotti")
cursor.execute("DROP TABLE IF EXISTS ordini")

cursor.execute("""
CREATE TABLE clienti (
    id_cliente INTEGER PRIMARY KEY,
    nome TEXT,
    città TEXT
)
""")

cursor.execute("""
CREATE TABLE prodotti (
    id_prodotto INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    prezzo REAL
)
""")

cursor.execute("""
CREATE TABLE ordini (
    id_ordine INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente INTEGER,
    id_prodotto INTEGER,
    quantità INTEGER,
    data_ordine TEXT
)
""")

cursor.executemany("""
INSERT INTO clienti VALUES (?, ?, ?)
""", [
    (1, "Luca", "Roma"),
    (2, "Anna", "Milano")
])

cursor.executemany("""
INSERT INTO prodotti VALUES (?, ?, ?, ?)
""", [
    (1, "mouse", "informatica", 25.99),
    (2, "tastiera", "informatica", 45.50),
    (3, "monitor", "informatica", 179.99),
    (4, "sedia", "arredamento", 120.00)
])

cursor.executemany("""
INSERT INTO ordini (id_cliente, id_prodotto, quantità, data_ordine)
VALUES (?, ?, ?, ?)
""", [
    (1, 1, 2, "2026-05-01"),
    (2, 3, 1, "2026-05-02"),
    (1, 2, 1, "2026-05-03"),
    (2, 4, 2, "2026-05-03")
])

conn.commit()
conn.close()