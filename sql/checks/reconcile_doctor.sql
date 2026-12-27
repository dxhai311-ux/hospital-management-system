WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM public.doctor) AS source_rows,
		(SELECT COUNT(*) FROM dw.dim_doctor WHERE is_current = TRUE) AS loaded_rows
)
SELECT *,
	CASE 
		WHEN (source_rows = loaded_rows) THEN True 
		ELSE FALSE  
	END AS is_match
FROM cte;