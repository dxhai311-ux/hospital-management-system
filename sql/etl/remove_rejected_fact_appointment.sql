DELETE FROM dw.fact_appointment
WHERE appointment_id IN (
    SELECT appointment_id
    FROM staging.appointment_rejected
);