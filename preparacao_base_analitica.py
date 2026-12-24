import pandas as pd
from conexao import engine

df_orders = pd.read_sql(
    "SELECT order_id, customer_id, order_status, order_purchase_timestamp FROM orders",
    engine
)

df_customers = pd.read_sql(
    "SELECT customer_id, customer_state, customer_city FROM customers",
    engine
)

df_items = pd.read_sql(
    "SELECT order_id, product_id, seller_id, price, freight_value FROM order_items",
    engine
)

df_products = pd.read_sql(
    "SELECT product_id, product_category_name FROM products",
    engine
)

df_categories = pd.read_sql(
    "SELECT * FROM category_translation",
    engine
)

df = df_orders.merge(
    df_customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

df = df.merge(
    df_items,
    on="order_id",
    how="inner",
    validate="one_to_many"
)

df = df.merge(
    df_products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

df = df.merge(
    df_categories,
    on="product_category_name",
    how="left",
    validate="many_to_one"
)

df["categoria"] = df["product_category_name_english"].fillna("uncategorized")

df["total_item"] = df["price"] + df["freight_value"]

df["ano"] = df["order_purchase_timestamp"].dt.year

df["mes"] = df["order_purchase_timestamp"].dt.month

df["ano_mes"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

print("DIMENSÕES DA BASE ANALÍTICA:")
print(df.shape)

print("\nPRIMEIROS REGISTROS:")
print(df.head())

print("\nNOVAS COLUNAS:")
print(df[[
    "categoria",
    "total_item",
    "ano",
    "mes",
    "ano_mes"
]].head())

print("\nVALORES AUSENTES:")
print(df.isnull().sum())

print("\nVALOR TOTAL DOS ITENS:")
print(df["total_item"].sum())

print("\nINDICADORES GERAIS:")

print("\nTOTAL DE PEDIDOS:")
print(df["order_id"].nunique())

print("\nTOTAL DE CLIENTES:")
print(df["customer_id"].nunique())

print("\nTOTAL DE PRODUTOS VENDIDOS:")
print(df["product_id"].nunique())

print("\nTOTAL DE ITENS VENDIDOS:")
print(len(df))

print("\nTICKET MÉDIO POR PEDIDO:")
print(
    df.groupby("order_id")["total_item"].sum().mean()
)

print("\nVALOR MÉDIO POR ITEM:")
print(df["total_item"].mean())

print("\nVALOR TOTAL POR ANO:")
print(
    df.groupby("ano")["total_item"]
    .sum()
    .sort_index()
)

print("\nQUANTIDADE DE PEDIDOS POR STATUS:")
print(df.groupby("order_status")["order_id"].nunique())

from pathlib import Path

arquivo = Path("base_analitica_olist.csv")

df.to_csv(
    arquivo,
    index=False,
    encoding="utf-8-sig"
)

print("\nARQUIVO EXPORTADO:")
print(arquivo.resolve())