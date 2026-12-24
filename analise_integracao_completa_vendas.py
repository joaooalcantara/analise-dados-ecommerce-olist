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

df_products = pd.read_sql(
    "SELECT product_id, product_category_name FROM products",
    engine
)

df_categories = pd.read_sql(
    "SELECT * FROM category_translation",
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

df_integrado = df_integrado.merge(
    df_products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

df_integrado = df_integrado.merge(
    df_categories,
    on="product_category_name",
    how="left",
    validate="many_to_one"
)

print("TOTAL DE REGISTROS:")
print(len(df_integrado))

print("\nPEDIDOS ÚNICOS:")
print(df_integrado["order_id"].nunique())

print("\nPRODUTOS ÚNICOS:")
print(df_integrado["product_id"].nunique())

print("\nCATEGORIAS MAIS VENDIDAS:")
print(
    df_integrado["product_category_name_english"]
    .value_counts()
    .head(10)
)

print("\nVALOR DOS PRODUTOS POR CATEGORIA:")
print(
    df_integrado.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nVALORES AUSENTES:")
print(df_integrado.isnull().sum())

print("\nPRODUTOS COM CATEGORIA ORIGINAL, MAS SEM TRADUÇÃO:")

print(
    df_integrado[
        df_integrado["product_category_name"].notna() &
        df_integrado["product_category_name_english"].isna()
    ]["product_category_name"].value_counts(dropna=False)
)

print("\nITENS SEM CATEGORIA ORIGINAL:")

print(
    df_integrado["product_category_name"].isnull().sum()
)