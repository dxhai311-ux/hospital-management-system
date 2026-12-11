WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM staging.appointment) AS total_rows,
		(SELECT COUNT(DISTINCT appointment_id) FROM staging.appointment) AS distinct_ids
)
SELECT *,
	CASE 
		WHEN total_rows = distinct_ids THEN True 
		ELSE False  
	END AS is_match
FROM cte;