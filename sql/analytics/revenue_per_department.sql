SELECT 
	dd.department_key,
	dd.department_name,
	SUM(fr.payment_amount) AS total_amount
FROM dw.fact_revenue fr 
JOIN dw.dim_department dd ON fr.department_key = dd.department_key
GROUP BY dd.department_key, dd.department_name
ORDER BY total_amount DESC;