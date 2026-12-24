import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        p.product_category_name,
        ct.product_category_name_english,
        oi.order_id,
        oi.product_id,
        oi.price,
        oi.freight_value
    FROM order_items oi
    INNER JOIN products p
        ON oi.product_id = p.product_id
    LEFT JOIN category_translation ct
        ON p.product_category_name = ct.product_category_name
""", engine)

df["categoria"] = (
    df["product_category_name_english"]
    .fillna("uncategorized")
)

df["total_item"] = df["price"] + df["freight_value"]

analise = (
    df.groupby("categoria")
    .agg(
        quantidade_itens=("product_id", "count"),
        quantidade_pedidos=("order_id", "nunique"),
        faturamento=("total_item", "sum"),
        ticket_medio_item=("total_item", "mean")
    )
    .reset_index()
)

analise = analise.sort_values(
    "faturamento",
    ascending=False
)

print("\nTOP 10 CATEGORIAS POR FATURAMENTO:")
print(analise.head(10).to_string(index=False))

print("\nTOP 10 CATEGORIAS POR QUANTIDADE DE ITENS:")
print(
    analise.sort_values(
        "quantidade_itens",
        ascending=False
    ).head(10).to_string(index=False)
)

print("\nTOTAL DE CATEGORIAS:")
print(analise["categoria"].nunique())

import matplotlib.pyplot as plt

top_faturamento = analise.head(10).sort_values(
    "faturamento",
    ascending=True
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_faturamento["categoria"],
    top_faturamento["faturamento"]
)

plt.title("Top 10 Categorias por Faturamento")
plt.xlabel("Faturamento (R$)")
plt.ylabel("Categoria")
plt.tight_layout()
plt.show()

top_quantidade = analise.sort_values(
    "quantidade_itens",
    ascending=False
).head(10).sort_values(
    "quantidade_itens",
    ascending=True
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_quantidade["categoria"],
    top_quantidade["quantidade_itens"]
)

plt.title("Top 10 Categorias por Quantidade de Itens")
plt.xlabel("Quantidade de itens")
plt.ylabel("Categoria")
plt.tight_layout()
plt.show()