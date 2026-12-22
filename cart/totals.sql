SELECT COALESCE(SUM(c.qty),0) AS units,
       COALESCE(SUM(c.qty * p.cents),0) AS total_cents
FROM cart c JOIN products p ON p.sku = c.sku;
