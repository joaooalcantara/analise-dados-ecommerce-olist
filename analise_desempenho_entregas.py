import pandas as pd
from conexao import engine

df = pd.read_sql("""
    SELECT
        order_id,
        order_status,
        order_purchase_timestamp,
        order_delivered_customer_date,
        order_estimated_delivery_date
    FROM orders
""", engine)

df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

df["order_delivered_customer_date"] = pd.to_datetime(
    df["order_delivered_customer_date"]
)

df["order_estimated_delivery_date"] = pd.to_datetime(
    df["order_estimated_delivery_date"]
)

entregues = df[
    (df["order_status"] == "delivered") &
    (df["order_delivered_customer_date"].notna()) &
    (df["order_estimated_delivery_date"].notna())
].copy()

entregues["dias_entrega"] = (
    entregues["order_delivered_customer_date"] -
    entregues["order_purchase_timestamp"]
).dt.days

entregues["atraso"] = (
    entregues["order_delivered_customer_date"] >
    entregues["order_estimated_delivery_date"]
)

print("\nTOTAL DE PEDIDOS ENTREGUES ANALISADOS:")
print(len(entregues))

print("\nTEMPO MÉDIO DE ENTREGA:")
print(entregues["dias_entrega"].mean())

print("\nTEMPO MEDIANO DE ENTREGA:")
print(entregues["dias_entrega"].median())

print("\nPEDIDOS ATRASADOS:")
print(entregues["atraso"].sum())

print("\nPERCENTUAL DE ATRASOS:")
print(entregues["atraso"].mean() * 100)

print("\nPERCENTUAL DE ENTREGAS NO PRAZO:")
print((~entregues["atraso"]).mean() * 100)