import pandas as pd
from conexao import engine

df_customers = pd.read_sql(
    "SELECT * FROM customers",
    engine
)

df_orders = pd.read_sql(
    "SELECT * FROM orders",
    engine
)

df_integrado = df_orders.merge(
    df_customers,
    on="customer_id",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE PEDIDOS:")
print(len(df_integrado))

print("\nPEDIDOS COM CLIENTE CORRESPONDENTE:")
print((df_integrado["_merge"] == "both").sum())

print("\nPEDIDOS SEM CLIENTE CORRESPONDENTE:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nESTADOS DOS CLIENTES:")
print(df_integrado["customer_state"].value_counts().head(10))

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())