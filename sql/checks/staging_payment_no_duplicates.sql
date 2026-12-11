WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM staging.payment) AS total_rows,
		(SELECT COUNT(DISTINCT payment_id) FROM staging.payment) AS distinct_ids 
)
SELECT *,
	CASE 
		WHEN total_rows = distinct_ids THEN True 
		ELSE False 
	END AS is_match
FROM cte;