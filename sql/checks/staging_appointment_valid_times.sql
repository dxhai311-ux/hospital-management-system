WITH cte AS (
	SELECT COUNT(*) AS invalid_rows
	FROM staging.appointment
	WHERE appointment_time < TIME '08:00' OR appointment_time > TIME '16:30'
)
SELECT 
	CASE
		WHEN invalid_rows = 0 THEN True 
		ELSE False  
	END AS is_match
FROM cte;