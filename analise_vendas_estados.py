import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        o.order_id,
        c.customer_state,
        oi.price,
        oi.freight_value
    FROM orders o
    INNER JOIN customers c
        ON o.customer_id = c.customer_id
    INNER JOIN order_items oi
        ON o.order_id = oi.order_id
""", engine)

df["total_item"] = df["price"] + df["freight_value"]

analise = (
    df.groupby("customer_state")
    .agg(
        quantidade_pedidos=("order_id", "nunique"),
        quantidade_itens=("order_id", "count"),
        faturamento=("total_item", "sum")
    )
    .reset_index()
)

analise = analise.sort_values(
    "faturamento",
    ascending=False
)

print("\nFATURAMENTO POR ESTADO:")
print(analise.to_string(index=False))

print("\nTOP 5 ESTADOS POR FATURAMENTO:")
print(analise.head(5).to_string(index=False))

print("\nTOTAL DE ESTADOS:")
print(analise["customer_state"].nunique())