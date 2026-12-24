import pandas as pd
from conexao import engine

df_sellers = pd.read_sql(
    "SELECT * FROM sellers",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_sellers.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_sellers.info())

print("\nTOTAL DE VENDEDORES:")
print(len(df_sellers))

print("\nVENDEDORES POR ESTADO:")
print(df_sellers["seller_state"].value_counts())

print("\nTOTAL DE CIDADES:")
print(df_sellers["seller_city"].nunique())

print("\nVALORES AUSENTES:")
print(df_sellers.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_sellers.duplicated().sum())

print("\nSELLER_ID DUPLICADOS:")
print(df_sellers["seller_id"].duplicated().sum())

print("\nQUANTIDADE DE ESTADOS:")
print(df_sellers["seller_state"].nunique())

print("\nQUANTIDADE DE CIDADES:")
print(df_sellers["seller_city"].nunique())