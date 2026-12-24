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

df_integrado = df_orders.merge(
    df_customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

df_integrado = df_integrado.merge(
    df_items,
    on="order_id",
    how="inner",
    validate="one_to_many"
)

print("TOTAL DE REGISTROS:")
print(len(df_integrado))

print("\nQUANTIDADE DE PEDIDOS ÚNICOS:")
print(df_integrado["order_id"].nunique())

print("\nQUANTIDADE DE CLIENTES ÚNICOS:")
print(df_integrado["customer_id"].nunique())

print("\nVALOR TOTAL DOS PRODUTOS:")
print(df_integrado["price"].sum())

print("\nVALOR TOTAL DO FRETE:")
print(df_integrado["freight_value"].sum())

print("\nVALOR TOTAL POR ESTADO DO CLIENTE:")
print(
    df_integrado.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())