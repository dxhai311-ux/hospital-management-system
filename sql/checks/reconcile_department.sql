WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM public.department) AS source_rows,
		(SELECT COUNT(*) FROM dw.dim_department) AS loaded_rows
)
SELECT *,
	CASE 
		WHEN (source_rows = loaded_rows) THEN True 
		ELSE FALSE  
	END AS is_match
FROM cte;