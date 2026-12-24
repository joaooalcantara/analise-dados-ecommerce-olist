import pandas as pd
from conexao import engine

df_items = pd.read_sql(
    "SELECT * FROM order_items",
    engine
)

df_products = pd.read_sql(
    "SELECT product_id, product_category_name FROM products",
    engine
)

df_integrado = df_items.merge(
    df_products,
    on="product_id",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE ITENS:")
print(len(df_integrado))

print("\nITENS COM PRODUTO CORRESPONDENTE:")
print((df_integrado["_merge"] == "both").sum())

print("\nITENS SEM PRODUTO CORRESPONDENTE:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nCATEGORIAS MAIS VENDIDAS:")
print(df_integrado["product_category_name"].value_counts().head(10))

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())