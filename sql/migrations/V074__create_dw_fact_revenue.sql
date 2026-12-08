-- Migration : V074
-- Description : Create table fact_revenue in dw
-- Author : Xuan Hai
-- Date : 2026-12-08

CREATE TABLE dw.fact_revenue (
    payment_id INT PRIMARY KEY,
    patient_key INT NOT NULL REFERENCES dw.dim_patient(patient_key),
    doctor_key INT NOT NULL REFERENCES dw.dim_doctor(doctor_key),
    department_key INT NOT NULL REFERENCES dw.dim_department(department_key),
    date_key INT NOT NULL REFERENCES dw.dim_date(date_key),
    payment_amount NUMERIC(12, 2) NOT NULL CHECK (payment_amount >= 0),
    payment_method VARCHAR(20) NOT NULL
);