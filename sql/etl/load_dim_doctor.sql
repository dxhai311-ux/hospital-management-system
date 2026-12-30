UPDATE dw.dim_doctor
SET valid_to = CURRENT_DATE, is_current = FALSE
WHERE is_current = True AND dw.dim_doctor.doctor_id IN (
    SELECT public.doctor.doctor_id
    FROM public.doctor 
    JOIN dw.dim_doctor ON public.doctor.doctor_id = dw.dim_doctor.doctor_id
    WHERE (dw.dim_doctor.specialty != public.doctor.specialty OR dw.dim_doctor.employment_status != public.doctor.employment_status) AND dw.dim_doctor.is_current = TRUE
);

INSERT INTO dw.dim_doctor (
    doctor_id, 
    full_name,
    gender,
    specialty,
    employment_status,
    valid_from,
    valid_to,
    is_current
)
SELECT
    d.doctor_id,
    d.full_name,
    d.gender,
    d.specialty,
    d.employment_status,
    CASE 
        WHEN EXISTS (
            SELECT 1 
            FROM dw.dim_doctor prev
            WHERE prev.doctor_id = d.doctor_id
        ) THEN CURRENT_DATE
        ELSE '2020-01-01'
    END AS valid_from,
    '9999-12-31' AS valid_to,
    TRUE AS is_current
FROM public.doctor d
LEFT JOIN dw.dim_doctor dd ON d.doctor_id = dd.doctor_id AND dd.is_current = TRUE
WHERE dd.doctor_id IS NULL;