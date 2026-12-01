-- Migration : V073
-- Description : Create table fact_appointment in dw
-- Author : Xuan Hai
-- Date : 2026-12-01

CREATE TABLE dw.fact_appointment (
    appointment_id INT PRIMARY KEY,
    patient_key INT NOT NULL REFERENCES dw.dim_patient(patient_key),
    doctor_key INT NOT NULL REFERENCES dw.dim_doctor(doctor_key),
    department_key INT NOT NULL REFERENCES dw.dim_department(department_key),
    date_key INT NOT NULL REFERENCES dw.dim_date(date_key),
    appointment_time TIME NOT NULL,
    appointment_status VARCHAR(20),
    room_id INT
);