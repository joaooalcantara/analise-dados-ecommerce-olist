import pandas as pd
from conexao import engine

df_orders = pd.read_sql(
    "SELECT order_id, order_status FROM orders",
    engine
)

df_payments = pd.read_sql(
    "SELECT * FROM order_payments",
    engine
)

df_integrado = df_payments.merge(
    df_orders,
    on="order_id",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE REGISTROS DE PAGAMENTO:")
print(len(df_integrado))

print("\nPAGAMENTOS COM PEDIDO CORRESPONDENTE:")
print((df_integrado["_merge"] == "both").sum())

print("\nPAGAMENTOS SEM PEDIDO CORRESPONDENTE:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nVALOR TOTAL DOS PAGAMENTOS:")
print(df_integrado["payment_value"].sum())

print("\nVALOR DOS PAGAMENTOS POR STATUS DO PEDIDO:")
print(
    df_integrado.groupby("order_status")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())