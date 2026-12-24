import pandas as pd
from conexao import engine

df_geolocation = pd.read_sql(
    "SELECT * FROM geolocation",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_geolocation.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_geolocation.info())

print("\nTOTAL DE REGISTROS:")
print(len(df_geolocation))

print("\nESTATÍSTICAS:")
print(df_geolocation.describe())

print("\nVALORES AUSENTES:")
print(df_geolocation.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_geolocation.duplicated().sum())

print("\nPREFIXOS DE CEP ÚNICOS:")
print(df_geolocation["geolocation_zip_code_prefix"].nunique())

print("\nESTADOS REPRESENTADOS:")
print(df_geolocation["geolocation_state"].nunique())

print("\nCIDADES REPRESENTADAS:")
print(df_geolocation["geolocation_city"].nunique())

print("\nCOORDENADAS FORA DOS LIMITES APROXIMADOS DO BRASIL:")
fora_brasil = df_geolocation[
    (df_geolocation["geolocation_lat"] < -34) |
    (df_geolocation["geolocation_lat"] > 6) |
    (df_geolocation["geolocation_lng"] < -74) |
    (df_geolocation["geolocation_lng"] > -34)
]

print("Total:", len(fora_brasil))
print(fora_brasil.head(10))

print("\nCOORDENADAS IGUAIS A ZERO:")
print(
    (
        (df_geolocation["geolocation_lat"] == 0) |
        (df_geolocation["geolocation_lng"] == 0)
    ).sum()
)

pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("\nTODOS OS REGISTROS COM COORDENADAS SUSPEITAS:")
print(
    fora_brasil[
        [
            "geolocation_zip_code_prefix",
            "geolocation_lat",
            "geolocation_lng",
            "geolocation_city",
            "geolocation_state"
        ]
    ].to_string(index=False)
)

print("\nREGISTROS SUSPEITOS POR ESTADO:")
print(fora_brasil["geolocation_state"].value_counts())