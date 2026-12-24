import pandas as pd
from conexao import engine

df_orders = pd.read_sql(
    "SELECT * FROM orders",
    engine
)

print(df_orders.head())

print("\nInformações da tabela:")
print(df_orders.info())

print("\nTotal de pedidos:", len(df_orders))

print("\nValores ausentes por coluna:")
print(df_orders.isnull().sum())

print("\nTotal de linhas duplicadas:")
print(df_orders.duplicated().sum())

print("\nIDs de pedidos duplicados:")
print(df_orders["order_id"].duplicated().sum())