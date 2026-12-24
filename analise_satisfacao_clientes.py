import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        review_id,
        order_id,
        review_score
    FROM order_reviews
""", engine)

print("\nTOTAL DE AVALIAÇÕES:")
print(len(df))

print("\nNOTA MÉDIA:")
print(df["review_score"].mean())

print("\nMEDIANA DAS AVALIAÇÕES:")
print(df["review_score"].median())

print("\nDISTRIBUIÇÃO DAS NOTAS:")
print(
    df["review_score"]
    .value_counts()
    .sort_index()
)

print("\nPERCENTUAL DE CADA NOTA:")
print(
    df["review_score"]
    .value_counts(normalize=True)
    .sort_index()
    .mul(100)
)

print("\nPERCENTUAL DE AVALIAÇÕES POSITIVAS:")
print(
    df["review_score"].isin([4, 5]).mean() * 100
)

print("\nPERCENTUAL DE AVALIAÇÕES NEGATIVAS:")
print(
    df["review_score"].isin([1, 2]).mean() * 100
)