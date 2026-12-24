import pandas as pd
from conexao import engine

df_items = pd.read_sql(
    "SELECT order_id, seller_id, price, freight_value FROM order_items",
    engine
)

df_sellers = pd.read_sql(
    "SELECT seller_id, seller_city, seller_state FROM sellers",
    engine
)

df_integrado = df_items.merge(
    df_sellers,
    on="seller_id",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE ITENS:")
print(len(df_integrado))

print("\nITENS COM VENDEDOR CORRESPONDENTE:")
print((df_integrado["_merge"] == "both").sum())

print("\nITENS SEM VENDEDOR CORRESPONDENTE:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nQUANTIDADE DE ITENS POR ESTADO DO VENDEDOR:")
print(df_integrado["seller_state"].value_counts().head(10))

print("\nVALOR DOS ITENS POR ESTADO DO VENDEDOR:")
print(
    df_integrado.groupby("seller_state")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())