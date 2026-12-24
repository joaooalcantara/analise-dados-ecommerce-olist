import pandas as pd
from conexao import engine

df_reviews = pd.read_sql(
    "SELECT * FROM order_reviews",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_reviews.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_reviews.info())

print("\nTOTAL DE REGISTROS:")
print(len(df_reviews))

print("\nESTATÍSTICAS DAS NOTAS:")
print(df_reviews["review_score"].describe())

print("\nDISTRIBUIÇÃO DAS NOTAS:")
print(df_reviews["review_score"].value_counts().sort_index())

print("\nVALORES AUSENTES:")
print(df_reviews.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_reviews.duplicated().sum())

print("\nAVALIAÇÕES DUPLICADAS:")
print(df_reviews.duplicated(
    subset=["review_id", "order_id"]
).sum())

print("\nNOTAS INVÁLIDAS:")
print(
    (~df_reviews["review_score"].between(1, 5)).sum()
)