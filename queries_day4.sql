-- 1. NON-CORRELATED SUBQUERY
SELECT *
FROM sales
WHERE amount > (SELECT AVG(amount) FROM sales);

-- 2. CORRELATED SUBQUERY
SELECT *
FROM sales s
WHERE amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s.region
);

-- 3. SINGLE CTE
WITH regional_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
)
SELECT * FROM regional_sales;

-- 4. TWO CHAINED CTEs
WITH regional_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
),
high_sales AS (
    SELECT *
    FROM regional_sales
    WHERE total_sales > 1000
)
SELECT * FROM high_sales;