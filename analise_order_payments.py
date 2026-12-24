import pandas as pd
from conexao import engine

df_payments = pd.read_sql(
    "SELECT * FROM order_payments",
    engine
)

print("PRIMEIROS REGISTROS:")
print(df_payments.head())

print("\nINFORMAÇÕES DA TABELA:")
print(df_payments.info())

print("\nTOTAL DE REGISTROS:")
print(len(df_payments))

print("\nESTATÍSTICAS:")
print(df_payments[["payment_value", "payment_installments"]].describe())

print("\nFORMAS DE PAGAMENTO:")
print(df_payments["payment_type"].value_counts())

print("\nVALORES AUSENTES:")
print(df_payments.isnull().sum())

print("\nLINHAS DUPLICADAS:")
print(df_payments.duplicated().sum())

print("\nPAGAMENTOS NEGATIVOS:")
print((df_payments["payment_value"] < 0).sum())

print("\nPAGAMENTOS IGUAIS A ZERO:")
print((df_payments["payment_value"] == 0).sum())

print("\nPAGAMENTOS COM ZERO PARCELAS:")
print((df_payments["payment_installments"] == 0).sum())

print("\nPARCELAS NEGATIVAS:")
print((df_payments["payment_installments"] < 0).sum())