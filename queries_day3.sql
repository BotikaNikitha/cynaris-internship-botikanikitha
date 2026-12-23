-- 1. COUNT
SELECT COUNT(*) AS total_sales
FROM sales;

-- 2. SUM
SELECT SUM(amount) AS total_amount
FROM sales;

-- 3. AVG
SELECT AVG(amount) AS average_amount
FROM sales;

-- 4. MAX
SELECT MAX(amount) AS highest_sale
FROM sales;

-- 5. MIN
SELECT MIN(amount) AS lowest_sale
FROM sales;

-- 6. GROUP BY REGION
SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region;

-- 7. GROUP BY PRODUCT
SELECT product, COUNT(*) AS total_orders
FROM sales
GROUP BY product;

-- 8. HAVING
SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region
HAVING SUM(amount) > 1000;

-- 9. GROUP BY MONTH
SELECT strftime('%Y-%m', sale_date) AS month,
       SUM(amount) AS monthly_sales
FROM sales
GROUP BY month;

-- 10. WINDOW FUNCTION
SELECT product, region, amount,
       SUM(amount) OVER (PARTITION BY region) AS region_total
FROM sales;

-- 11. TOP 10 PRODUCTS BY SALES QUANTITY
SELECT product, SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 10;

-- 12. MONTHLY REVENUE COMPARISON
SELECT
    strftime('%Y-%m', sale_date) AS month,
    SUM(amount) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;

-- 13. MONTH-OVER-MONTH REVENUE GROWTH
WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', sale_date) AS month,
        SUM(amount) AS revenue
    FROM sales
    GROUP BY month
)
SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue,
    revenue - LAG(revenue) OVER (ORDER BY month) AS revenue_change
FROM monthly_revenue
ORDER BY month;