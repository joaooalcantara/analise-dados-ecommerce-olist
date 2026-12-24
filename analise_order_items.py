import pandas as pd
from conexao import engine

df_items = pd.read_sql(
    "SELECT * FROM order_items",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_items.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_items.info())

print("\nTOTAL DE REGISTROS:")
print(len(df_items))

print("\nESTATÍSTICAS DE PREÇO E FRETE:")
print(df_items[["price", "freight_value"]].describe())

print("\nVALORES AUSENTES:")
print(df_items.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_items.duplicated().sum())

print("\nITENS DUPLICADOS POR PEDIDO:")
print(df_items.duplicated(
    subset=["order_id", "order_item_id"]
).sum())

print("\nPREÇOS NEGATIVOS:")
print((df_items["price"] < 0).sum())

print("\nFRETES NEGATIVOS:")
print((df_items["freight_value"] < 0).sum())