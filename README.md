Analisi delle vendite
  Progetto con SQL + Python per analizzare le vendite di un'attività e rappresentazione grafica dei risultati con pandas e matplotlib.

Obiettivi:
- trend temporali
- analisi su singoli clienti
- analisi su singoli prodotti

Database utilizzati: 
- clienti (id_cliente, nome, città)
- prodotti (id_prodotti, nome, categoria, prezzo)
- ordini (id_ordine, id_cliente, id_prodotto, quantità, data_ordine, totale)

Analisi effettuate:
- quantità totali vendute
- vendite per prodotto
- acquisti per cliente
- fatturato per prodotto
- fatturato totale
- andamento nel tempo

  Visualizzazioni:
  - grafico a barre con le vendite per prodotto
  - grafico a barre con gli acquisti per cliente
  - grafico a linee con l'andamento nel tempo
  - grafico a barre con fatturato per prodotto
 
  Insights:
  - si nota che ci sono due prodotti, che vengono venduti il doppio rispetto per gli altri
  - tra i due clienti presenti, il numero degli acquisti è lo stesso
  - l'andamento nel tempo ci mostra come, dopo un calo iniziale, le vendite si presentano in grande crescita
  - le sedie portano degli incassi molto alti, più alti rispetto al monitor (che ha comunque ottimi numeri),
    ma addirittura 5 volte maggiori rispetto alle tastiere e ai mouse.
    
