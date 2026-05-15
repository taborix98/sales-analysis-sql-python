import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

sql = """
SELECT 
    clienti.nome AS cliente,
    prodotti.nome AS prodotto,
    prodotti.prezzo,
    ordini.quantità,
    ordini.data_ordine,
    prodotti.prezzo * ordini.quantità AS totale
FROM ordini
JOIN clienti ON ordini.id_cliente = clienti.id_cliente
JOIN prodotti ON ordini.id_prodotto = prodotti.id_prodotto
"""
#stampiamo il df creato con sql e in formato pandas
df = pd.read_sql_query(sql, conn)
print(df)

#calcoliamo il totale delle vendite
print("\nTotale prodotti venduti:")
print(df["quantità"].sum())

#calcoliamo le vendite per ogni prodotto
print("\nVendite per prodotto:")
print(df.groupby("prodotto")["quantità"].sum())

import matplotlib.pyplot as plt
#creiamo un grafico a barre con le vendite per prodotto
vendite_prodotto = df.groupby("prodotto")["quantità"].sum()

vendite_prodotto.plot(kind="bar")

plt.title("Vendite per prodotto")
plt.xlabel("Prodotto")
plt.ylabel("Quantità venduta")

plt.show()

#creiamo un grafico a barre con le vendite per cliente
vendite_cliente = df.groupby("cliente")["quantità"].sum()

vendite_cliente.plot(kind="bar")

plt.title("Vendite per cliente")
plt.xlabel("Cliente")
plt.ylabel("Quantità acquistata")

plt.show()

#creiamo con un grafico che rappresenti l'andamento nel tempo
df["data_ordine"] = pd.to_datetime(df["data_ordine"])

vendite_data = df.groupby("data_ordine")["quantità"].sum()

vendite_data.plot(kind="line", marker="o")

plt.title("Andamento vendite nel tempo")
plt.xlabel("Data")
plt.ylabel("Quantità venduta")

plt.xticks(rotation=45)

plt.show()

#calcoliamo il fatturato totale
print(f"Fatturato totale: €{df['totale'].sum():.2f}")

#calcoliamo il fatturato per ogni prodotto
print("\nFatturato per prodotto:")
print(df.groupby("prodotto")["totale"].sum())

#creiamo un dataframe con il il fatturato per ogni prodotto e facciamo un grafico a barre con i risultati
fatturato_prodotto = df.groupby("prodotto")["totale"].sum()

fatturato_prodotto.plot(kind="bar")

plt.title("Fatturato per prodotto")
plt.xlabel("Prodotto")
plt.ylabel("Fatturato (€)")

plt.show()