-- Migration : V075
-- Description : Alter dimension table for SCD2
-- Author : Xuan Hai
-- Date : 2026-12-12

ALTER TABLE dw.dim_doctor 
    ADD COLUMN valid_from DATE NOT NULL DEFAULT '2020-01-01',
    ADD COLUMN valid_to DATE,
    ADD COLUMN is_current BOOLEAN NOT NULL DEFAULT TRUE;

ALTER TABLE dw.dim_doctor 
    DROP CONSTRAINT dim_doctor_doctor_id_key;

CREATE UNIQUE INDEX uq_dim_doctor_current
ON dw.dim_doctor (doctor_id)
WHERE is_current = TRUE;