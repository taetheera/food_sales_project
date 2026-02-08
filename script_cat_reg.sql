SELECT 
    COALESCE("Category", 'Grand Total') AS "Category",
    SUM("TotalPrice") FILTER (WHERE "Region" = 'East')::BIGINT AS "East",
    SUM("TotalPrice") FILTER (WHERE "Region" = 'West')::BIGINT AS "West",
    SUM("TotalPrice")::BIGINT AS "Grand Total"
	INTO cat_reg
FROM 
    food_sales
GROUP BY 
    ROLLUP ("Category")
ORDER BY 
    ("Category" IS NULL), "Category";