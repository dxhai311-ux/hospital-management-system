INSERT INTO dw.fact_appointment (
    appointment_id,
    patient_key,
    doctor_key,
    department_key,
    date_key,
    appointment_time,
    appointment_status,
    room_id
)
SELECT 
    a.appointment_id,
    p.patient_key,
    d.doctor_key,
    dept.department_key,
    dd.date_key,
    a.appointment_time,
    a.appointment_status,
    a.room_id
FROM staging.appointment a 
JOIN dw.dim_patient p ON a.patient_id = p.patient_id
JOIN dw.dim_doctor d ON a.doctor_id = d.doctor_id AND d.valid_from <= a.appointment_date AND d.valid_to > a.appointment_date
JOIN dw.dim_department dept ON a.department_id = dept.department_id
JOIN dw.dim_date dd ON a.appointment_date = dd.full_date
ON CONFLICT (appointment_id) DO UPDATE SET 
    patient_key = EXCLUDED.patient_key,
    doctor_key = EXCLUDED.doctor_key,
    department_key = EXCLUDED.department_key,
    date_key = EXCLUDED.date_key,
    appointment_time = EXCLUDED.appointment_time,
    appointment_status = EXCLUDED.appointment_status,
    room_id = EXCLUDED.room_id;