import pandas as pd
import matplotlib.pyplot as plt
from conexao import engine

df_mensal = pd.read_sql("""
    SELECT
        DATE_TRUNC('month', o.order_purchase_timestamp) AS mes,
        SUM(oi.price + oi.freight_value) AS faturamento
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY 1
    ORDER BY 1
""", engine)

df_categoria = pd.read_sql("""
    SELECT
        COALESCE(ct.product_category_name_english, 'uncategorized') AS categoria,
        SUM(oi.price + oi.freight_value) AS faturamento
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    LEFT JOIN category_translation ct
        ON p.product_category_name = ct.product_category_name
    GROUP BY 1
    ORDER BY faturamento DESC
    LIMIT 10
""", engine)

df_estado = pd.read_sql("""
    SELECT
        c.customer_state AS estado,
        SUM(oi.price + oi.freight_value) AS faturamento
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY 1
    ORDER BY faturamento DESC
    LIMIT 10
""", engine)

df_reviews = pd.read_sql("""
    SELECT
        review_score,
        COUNT(*) AS quantidade
    FROM order_reviews
    GROUP BY review_score
    ORDER BY review_score
""", engine)

df_mensal["mes"] = pd.to_datetime(df_mensal["mes"])

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

axes[0, 0].plot(
    df_mensal["mes"],
    df_mensal["faturamento"],
    marker="o"
)
axes[0, 0].set_title("Faturamento mensal")
axes[0, 0].set_xlabel("Mês")
axes[0, 0].set_ylabel("Faturamento (R$)")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True)

axes[0, 1].barh(
    df_categoria["categoria"],
    df_categoria["faturamento"]
)
axes[0, 1].set_title("Top 10 categorias por faturamento")
axes[0, 1].set_xlabel("Faturamento (R$)")
axes[0, 1].invert_yaxis()

axes[1, 0].barh(
    df_estado["estado"],
    df_estado["faturamento"]
)
axes[1, 0].set_title("Top 10 estados por faturamento")
axes[1, 0].set_xlabel("Faturamento (R$)")
axes[1, 0].invert_yaxis()

axes[1, 1].bar(
    df_reviews["review_score"].astype(str),
    df_reviews["quantidade"]
)
axes[1, 1].set_title("Distribuição das avaliações")
axes[1, 1].set_xlabel("Nota")
axes[1, 1].set_ylabel("Quantidade de avaliações")

plt.tight_layout()
plt.show()