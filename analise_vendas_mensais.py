import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        oi.order_id,
        oi.price,
        oi.freight_value,
        o.order_purchase_timestamp
    FROM order_items oi
    INNER JOIN orders o
        ON oi.order_id = o.order_id
""", engine)

df["total_item"] = df["price"] + df["freight_value"]

df["ano_mes"] = (
    pd.to_datetime(df["order_purchase_timestamp"])
    .dt.to_period("M")
    .astype(str)
)

faturamento_mensal = (
    df.groupby("ano_mes")["total_item"]
    .sum()
    .reset_index()
)

print("\nFATURAMENTO MENSAL:")
print(faturamento_mensal.to_string(index=False))

print("\nMÊS COM MAIOR FATURAMENTO:")
print(
    faturamento_mensal.loc[
        faturamento_mensal["total_item"].idxmax()
    ]
)

print("\nMÊS COM MENOR FATURAMENTO:")
print(
    faturamento_mensal.loc[
        faturamento_mensal["total_item"].idxmin()
    ]
)

import matplotlib.pyplot as plt

plt.figure(figsize=(14, 6))

plt.plot(
    faturamento_mensal["ano_mes"],
    faturamento_mensal["total_item"],
    marker="o"
)

plt.title("Evolução do Faturamento Mensal")
plt.xlabel("Mês")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

plt.show()