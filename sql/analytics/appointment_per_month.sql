-- Author : Xuan Hai
-- Date : 2026-12-08

SELECT 
	dd.calendar_year AS year,
	dd.calendar_month AS month,
	COUNT(*) AS total
FROM dw.fact_appointment fa 
JOIN dw.dim_date dd ON fa.date_key = dd.date_key
GROUP BY dd.calendar_year, dd.calendar_month
ORDER BY dd.calendar_year, dd.calendar_month;