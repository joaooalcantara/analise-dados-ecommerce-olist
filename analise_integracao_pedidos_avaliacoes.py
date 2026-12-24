import pandas as pd
from conexao import engine

df_orders = pd.read_sql(
    "SELECT order_id, order_status FROM orders",
    engine
)

df_reviews = pd.read_sql(
    "SELECT review_id, order_id, review_score FROM order_reviews",
    engine
)

df_integrado = df_reviews.merge(
    df_orders,
    on="order_id",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE AVALIAÇÕES:")
print(len(df_integrado))

print("\nAVALIAÇÕES COM PEDIDO CORRESPONDENTE:")
print((df_integrado["_merge"] == "both").sum())

print("\nAVALIAÇÕES SEM PEDIDO CORRESPONDENTE:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nNOTA MÉDIA GERAL:")
print(df_integrado["review_score"].mean())

print("\nNOTA MÉDIA POR STATUS DO PEDIDO:")
print(
    df_integrado.groupby("order_status")["review_score"]
    .mean()
    .sort_values(ascending=False)
)

print("\nQUANTIDADE DE AVALIAÇÕES POR NOTA:")
print(df_integrado["review_score"].value_counts().sort_index())

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())