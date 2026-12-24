INSERT INTO dw.fact_revenue (
    payment_id,
    patient_key,
    doctor_key,
    department_key,
    date_key,
    payment_amount,
    payment_method
)
SELECT 
    p.payment_id,
    dp.patient_key,
    dd.doctor_key,
    ddept.department_key,
    ddate.date_key,
    p.payment_amount,
    p.payment_method
FROM staging.payment p
JOIN dw.dim_patient dp ON p.patient_id = dp.patient_id
JOIN dw.dim_doctor dd ON p.doctor_id = dd.doctor_id AND dd.valid_from <= p.payment_date AND dd.valid_to > p.payment_date
JOIN dw.dim_department ddept ON p.department_id = ddept.department_id
JOIN dw.dim_date ddate ON p.payment_date = ddate.full_date
ON CONFLICT (payment_id) DO UPDATE SET 
    patient_key = EXCLUDED.patient_key,
    doctor_key = EXCLUDED.doctor_key,
    department_key = EXCLUDED.department_key,
    date_key = EXCLUDED.date_key,
    payment_amount = EXCLUDED.payment_amount,
    payment_method = EXCLUDED.payment_method;