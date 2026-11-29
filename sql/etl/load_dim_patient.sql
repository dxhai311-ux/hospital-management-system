INSERT INTO dw.dim_patient (
    patient_id, 
    full_name, 
    date_of_birth,
    gender
)
SELECT 
    patient_id,
    full_name,
    date_of_birth,
    gender
FROM staging.patient
ON CONFLICT (patient_id)
DO UPDATE SET 
    full_name = EXCLUDED.full_name,
    date_of_birth = EXCLUDED.date_of_birth,
    gender = EXCLUDED.gender;