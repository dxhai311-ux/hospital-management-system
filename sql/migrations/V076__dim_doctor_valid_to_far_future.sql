-- Migration : V076
-- Description : Update dim_doctor.valid_to to a far future date (9999-12-31) for all records in dw.dim_doctor table
-- Author : Xuan Hai
-- Date : 2026-12-24

UPDATE dw.dim_doctor
SET valid_to = '9999-12-31'
WHERE valid_to IS NULL;

ALTER TABLE dw.dim_doctor 
ALTER COLUMN valid_to SET DEFAULT '9999-12-31';

ALTER TABLE dw.dim_doctor 
ALTER COLUMN valid_to SET NOT NULL;