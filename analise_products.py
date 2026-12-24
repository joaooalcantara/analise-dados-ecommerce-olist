import pandas as pd
from conexao import engine

df_products = pd.read_sql(
    "SELECT * FROM products",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_products.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_products.info())

print("\nTOTAL DE PRODUTOS:")
print(len(df_products))

print("\nESTATÍSTICAS:")
print(df_products.describe())

print("\nVALORES AUSENTES:")
print(df_products.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_products.duplicated().sum())

print("\nPRODUCT_ID DUPLICADOS:")
print(df_products["product_id"].duplicated().sum())

print("\nCATEGORIAS DE PRODUTOS:")
print(df_products["product_category_name"].nunique())

print("\nPRODUTOS POR CATEGORIA:")
print(df_products["product_category_name"].value_counts().head(15))

print("\nVALORES IGUAIS OU MENORES QUE ZERO:")
colunas = [
    "product_name_length",
    "product_description_length",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_heigth_cm",
    "product_width_cm"
]

for coluna in colunas:
    print(coluna, (df_products[coluna] <= 0).sum())

    print("\nPRODUTOS COM PESO MENOR OU IGUAL A ZERO:")
    print(
        df_products[
            df_products["product_weight_g"] <= 0
            ][["product_id", "product_weight_g"]]
    )

    print("\nPRODUTOS COM DADOS DE DIMENSÕES AUSENTES:")
    print(
        df_products[
            df_products[
                ["product_weight_g", "product_length_cm",
                 "product_heigth_cm", "product_width_cm"]
            ].isnull().any(axis=1)
        ]
    )