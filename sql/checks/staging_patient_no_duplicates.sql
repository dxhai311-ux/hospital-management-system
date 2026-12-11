WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM staging.patient) AS total_rows,
		(SELECT COUNT(DISTINCT patient_id) FROM staging.patient) AS distinct_ids
)
SELECT *,
	CASE 
		WHEN total_rows = distinct_ids THEN True  
		ELSE False 
	END AS is_match
FROM cte;