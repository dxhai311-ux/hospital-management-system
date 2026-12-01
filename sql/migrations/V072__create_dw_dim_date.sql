-- Migration : V072
-- Description : Create table dim_date in dw
-- Author : Xuan Hai
-- Date : 2026-12-01

CREATE TABLE dw.dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    calendar_year INT NOT NULL,
    calendar_quarter INT NOT NULL,
    calendar_month INT NOT NULL,
    day_of_week INT NOT NULL
);