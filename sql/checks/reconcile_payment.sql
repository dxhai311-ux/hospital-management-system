WITH cte AS (
	SELECT 
		(SELECT COUNT(*) FROM public.payment) AS source_rows,
		(SELECT COUNT(*) FROM dw.fact_revenue) AS loaded_rows,
		(SELECT COUNT(*) FROM staging.payment_rejected) AS rejected_rows
)
SELECT *,
	CASE 
		WHEN (loaded_rows + rejected_rows) = source_rows THEN True 
		ELSE False
	END AS is_match
FROM cte;