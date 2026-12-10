SELECT 
	dd.calendar_year AS year,
	dd.calendar_month AS month,
	SUM(fr.payment_amount) AS total_amount
FROM dw.fact_revenue fr 
JOIN dw.dim_date dd ON fr.date_key = dd.date_key
GROUP BY dd.calendar_year, dd.calendar_month
ORDER BY year ASC, month ASC;