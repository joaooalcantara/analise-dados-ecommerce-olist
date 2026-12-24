import pandas as pd
from conexao import engine

df_customers = pd.read_sql(
    "SELECT * FROM customers",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_customers.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_customers.info())

print("\nTOTAL DE CLIENTES:")
print(len(df_customers))

print("\nCLIENTES POR ESTADO:")
print(df_customers["customer_state"].value_counts())

print("\nTOTAL DE CIDADES:")
print(df_customers["customer_city"].nunique())

print("\nVALORES AUSENTES:")
print(df_customers.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_customers.duplicated().sum())

print("\nCUSTOMER_ID DUPLICADOS:")
print(df_customers["customer_id"].duplicated().sum())

print("\nCONSUMIDORES ÚNICOS:")
print(df_customers["customer_unique_id"].nunique())

print("\nQUANTIDADE DE ESTADOS:")
print(df_customers["customer_state"].nunique())