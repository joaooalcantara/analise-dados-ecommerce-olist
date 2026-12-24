import pandas as pd
from conexao import engine

df_products = pd.read_sql(
    "SELECT product_id, product_category_name FROM products",
    engine
)

df_category = pd.read_sql(
    "SELECT * FROM category_translation",
    engine
)

df_integrado = df_products.merge(
    df_category,
    on="product_category_name",
    how="left",
    indicator=True,
    validate="many_to_one"
)

print("TOTAL DE PRODUTOS:")
print(len(df_integrado))

print("\nPRODUTOS COM CATEGORIA TRADUZIDA:")
print((df_integrado["_merge"] == "both").sum())

print("\nPRODUTOS SEM CORRESPONDÊNCIA:")
print((df_integrado["_merge"] == "left_only").sum())

print("\nCATEGORIAS SEM TRADUÇÃO:")
print(
    df_integrado[
        (df_integrado["_merge"] == "left_only") &
        (df_integrado["product_category_name"].notna())
    ]["product_category_name"].unique()
)

print("\nPRODUTOS SEM CATEGORIA CADASTRADA:")
print(df_integrado["product_category_name"].isnull().sum())

print("\nQUANTIDADE DE PRODUTOS POR CATEGORIA SEM TRADUÇÃO:")

print(
    df_integrado[
        df_integrado["product_category_name"].isin([
            "pc_gamer",
            "portateis_cozinha_e_preparadores_de_alimentos"
        ])
    ]["product_category_name"].value_counts()
)