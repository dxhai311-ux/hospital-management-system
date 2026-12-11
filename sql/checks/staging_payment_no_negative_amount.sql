WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM staging.payment WHERE payment_amount < 0) AS negative_rows
)
SELECT *,
	CASE 
		WHEN negative_rows = 0 THEN True 
		ELSE False 
	END AS is_match
FROM cte;