WITH cte AS (
	SELECT 
		(SELECT SUM(payment_amount) FROM public.payment) AS source_amount,
		(SELECT SUM(payment_amount) FROM dw.fact_revenue) AS loaded_amount,
		(SELECT SUM(payment_amount) FROM staging.payment_rejected) AS rejected_amount
)
SELECT *,
	CASE 
		WHEN rejected_amount + loaded_amount = source_amount THEN True 
		ELSE False  
	END AS is_match
FROM cte;