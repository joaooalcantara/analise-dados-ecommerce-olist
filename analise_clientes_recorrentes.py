import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        c.customer_unique_id,
        o.order_id
    FROM orders o
    INNER JOIN customers c
        ON o.customer_id = c.customer_id
""", engine)

compras_cliente = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
    .reset_index(name="quantidade_compras")
)

total_clientes = len(compras_cliente)

recorrentes = compras_cliente[
    compras_cliente["quantidade_compras"] > 1
]

print("\nTOTAL DE CONSUMIDORES ÚNICOS:")
print(total_clientes)

print("\nCONSUMIDORES RECORRENTES:")
print(len(recorrentes))

print("\nPERCENTUAL DE RECORRENTES:")
print(len(recorrentes) / total_clientes * 100)

print("\nMÉDIA DE COMPRAS POR CONSUMIDOR:")
print(compras_cliente["quantidade_compras"].mean())

print("\nTOP 10 CONSUMIDORES POR QUANTIDADE DE COMPRAS:")
print(
    compras_cliente.sort_values(
        "quantidade_compras",
        ascending=False
    ).head(10).to_string(index=False)
)