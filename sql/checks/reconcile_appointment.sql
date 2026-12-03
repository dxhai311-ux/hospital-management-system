WITH cte AS (
SELECT 
	(SELECT COUNT(*) FROM public.appointment) AS source_rows,
	(SELECT COUNT(*) FROM dw.fact_appointment) AS loaded_rows,
	(SELECT COUNT(*) FROM staging.appointment_rejected) AS rejected_rows
)
	SELECT *,
		CASE 
			WHEN (loaded_rows + rejected_rows) = source_rows THEN True  
			ELSE False
		END AS is_match
	FROM cte;