INSERT INTO dw.dim_date (
    date_key,
    full_date,
    calendar_year,
    calendar_quarter,
    calendar_month,
    day_of_week
)
SELECT 
    TO_CHAR(d, 'YYYYMMDD')::INT,
    d::DATE,
    EXTRACT(YEAR FROM d),
    EXTRACT(QUARTER FROM d),
    EXTRACT(MONTH FROM d),
    EXTRACT(ISODOW FROM d)
FROM generate_series(DATE '2020-01-01', DATE '2030-12-31', INTERVAL '1 day') AS d
ON CONFLICT (date_key) DO NOTHING;