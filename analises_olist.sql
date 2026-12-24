ALTER TABLE order_reviews
DROP CONSTRAINT order_reviews_pkey;

ALTER TABLE order_reviews
ADD CONSTRAINT order_reviews_pkey
PRIMARY KEY (review_id, order_id);

INSERT INTO order_reviews
SELECT *
FROM order_reviews_staging;

SELECT COUNT(*) FROM order_reviews;

DROP TABLE order_reviews_staging;

SELECT 'customers' AS tabela, COUNT(*) AS registros FROM customers
UNION ALL
SELECT 'sellers', COUNT(*) FROM sellers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'category_translation', COUNT(*) FROM category_translation
UNION ALL
SELECT 'geolocation', COUNT(*) FROM geolocation
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'order_payments', COUNT(*) FROM order_payments
UNION ALL
SELECT 'order_reviews', COUNT(*) FROM order_reviews;

SELECT
    order_status,
    COUNT(*) AS total_pedidos
FROM orders
GROUP BY order_status
ORDER BY total_pedidos DESC;

SELECT
    EXTRACT(YEAR FROM order_purchase_timestamp) AS ano,
    COUNT(*) AS total_pedidos
FROM orders
GROUP BY ano
ORDER BY ano;

SELECT
    EXTRACT(YEAR FROM o.order_purchase_timestamp) AS ano,
    ROUND(SUM(oi.price)::numeric, 2) AS faturamento
FROM orders o
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY ano
ORDER BY ano;

SELECT
    COALESCE(ct.product_category_name_english, 'uncategorized') AS categoria,
    ROUND(SUM(oi.price)::numeric, 2) AS faturamento
FROM order_items oi
INNER JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
GROUP BY categoria
ORDER BY faturamento DESC
LIMIT 10;

SELECT
    payment_type,
    COUNT(*) AS quantidade_pagamentos,
    ROUND(SUM(payment_value)::numeric, 2) AS valor_total
FROM order_payments
GROUP BY payment_type
ORDER BY quantidade_pagamentos DESC;

SELECT
    ROUND(AVG(total_pedido)::numeric, 2) AS ticket_medio,
    ROUND(MAX(total_pedido)::numeric, 2) AS maior_pedido,
    ROUND(MIN(total_pedido)::numeric, 2) AS menor_pedido
FROM (
    SELECT
        order_id,
        SUM(price) AS total_pedido
    FROM order_items
    GROUP BY order_id
) AS pedidos;

SELECT
    c.customer_state AS estado,
    COUNT(o.order_id) AS total_pedidos
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
GROUP BY c.customer_state
ORDER BY total_pedidos DESC
LIMIT 10;

SELECT
    COUNT(*) AS total_pedidos,
    COUNT(*) FILTER (
        WHERE order_status = 'delivered'
    ) AS pedidos_entregues,
    ROUND(
        COUNT(*) FILTER (
            WHERE order_status = 'delivered'
        ) * 100.0 / COUNT(*),
        2
    ) AS percentual_entregue
FROM orders;

SELECT
    ROUND(
        AVG(
            EXTRACT(EPOCH FROM (
                order_delivered_customer_date -
                order_purchase_timestamp
            )) / 86400
        )::numeric,
        2
    ) AS media_dias_entrega
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL;

SELECT
    COUNT(*) AS total_entregues,
    COUNT(*) FILTER (
        WHERE order_delivered_customer_date >
              order_estimated_delivery_date
    ) AS pedidos_atrasados,
    ROUND(
        COUNT(*) FILTER (
            WHERE order_delivered_customer_date >
                  order_estimated_delivery_date
        ) * 100.0 / COUNT(*),
        2
    ) AS percentual_atrasado
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;

SELECT
    ROUND(AVG(review_score)::numeric, 2) AS avaliacao_media,
    COUNT(*) AS total_avaliacoes,
    COUNT(*) FILTER (
        WHERE review_score = 5
    ) AS avaliacoes_nota_5
FROM order_reviews;

SELECT
    c.customer_state AS estado,
    ROUND(SUM(oi.price)::numeric, 2) AS faturamento
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY faturamento DESC
LIMIT 10;
