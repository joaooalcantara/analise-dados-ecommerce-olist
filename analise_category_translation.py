import pandas as pd
from conexao import engine

df_category = pd.read_sql(
    "SELECT * FROM category_translation",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_category.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_category.info())

print("\nTOTAL DE REGISTROS:")
print(len(df_category))

print("\nVALORES AUSENTES:")
print(df_category.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_category.duplicated().sum())

print("\nCATEGORIAS ORIGINAIS ÚNICAS:")
print(df_category["product_category_name"].nunique())

print("\nCATEGORIAS TRADUZIDAS ÚNICAS:")
print(df_category["product_category_name_english"].nunique())