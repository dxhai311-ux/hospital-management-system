-- Author : Xuan Hai
-- Date : 2026-12-08

SELECT 
	dd.calendar_year AS year,
	dd2.department_key,
	dd2.department_name,
	COUNT(*) AS total
FROM dw.fact_appointment fa 
JOIN dw.dim_date dd ON dd.date_key = fa.date_key 
JOIN dw.dim_department dd2 ON fa.department_key = dd2.department_key
GROUP BY dd.calendar_year, dd2.department_key, dd2.department_name 
ORDER BY dd.calendar_year ASC, total DESC;