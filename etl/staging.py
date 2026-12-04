from etl.transform import (
    transform_appointment, 
    transform_patient,
    split_invalid_times,
    split_duplicate_patients
)
from etl.extract import (
    extract_appointment,
    extract_patient
)
from data_generator.database import engine
from datetime import datetime
import logging 

def write_to_staging(df, table_name):
    return df.to_sql(table_name, engine, schema="staging", if_exists="replace", index=False)

def write_rejected(df, table_name, reason):
    df = df.copy()
    df["reject_reason"] = reason
    df["rejected_at"] = datetime.now()
    return df.to_sql(f"{table_name}_rejected", engine, schema="staging", if_exists="replace", index=False)

def stage_patient():
    df = extract_patient()
    logging.info(f"Extracted {len(df)} rows from patient table")
    unique_df, duplicate_df = split_duplicate_patients(df)
    clean_df = transform_patient(unique_df)
    logging.info(f"Transformed {len(clean_df)} rows for patient table")
    write_to_staging(clean_df, "patient")
    logging.info(f"Wrote {len(clean_df)} rows to staging.patient")
    write_rejected(duplicate_df, "patient", "duplicate patient (same name, date_of_birth, phone, address)")
    logging.info(f"Wrote {len(duplicate_df)} rows to staging.patient_rejected for duplicates")

def stage_appointment():
    df = extract_appointment()
    logging.info(f"Extracted {len(df)} rows from appointment table")
    clean_df = transform_appointment(df)
    logging.info(f"Transformed {len(clean_df)} rows for appointment table")
    valid_df, invalid_df = split_invalid_times(clean_df)
    write_to_staging(valid_df, "appointment")
    logging.info(f"Wrote {len(valid_df)} rows to staging.appointment")
    write_rejected(invalid_df, "appointment", "appointment_time outside 08:00 - 16:30")
    logging.info(f"Wrote {len(invalid_df)} rows to staging.appointment_rejected for invalid times")

def stage_all():
    stage_patient()
    stage_appointment()

if __name__ == "__main__":
    stage_all()