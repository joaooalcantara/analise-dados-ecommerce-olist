import pandas as pd
from conexao import engine

df_orders = pd.read_sql(
    "SELECT * FROM orders",
    engine
)

print("VALORES AUSENTES:")
print(df_orders.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_orders.duplicated().sum())

print("\nIDS DE PEDIDOS DUPLICADOS:")
print(df_orders["order_id"].duplicated().sum())