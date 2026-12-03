WITH cte AS (
SELECT
	(SELECT COUNT(*) FROM public.patient) AS source_rows,
	(SELECT COUNT(*) FROM dw.dim_patient) AS loaded_rows,
	(SELECT COUNT(*) FROM staging.patient_rejected) AS rejected_rows
)
SELECT *,
	CASE
		WHEN (loaded_rows + rejected_rows) = source_rows THEN True
		ELSE False
	END AS is_match
	FROM cte;