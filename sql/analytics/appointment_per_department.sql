-- Author : Xuan Hai
-- Date : 2026-12-08

SELECT 
	dd.department_key,
	dd.department_name,
	COUNT(*) AS total
FROM dw.fact_appointment fa 
JOIN dw.dim_department dd ON fa.department_key = dd.department_key
GROUP BY dd.department_key, dd.department_name
ORDER BY total DESC;