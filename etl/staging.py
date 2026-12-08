from etl.transform import (
    transform_appointment, 
    transform_patient,
    transform_payment,
    split_invalid_times,
    split_duplicate_patients,
    split_invalid_payment_dates
)
from etl.extract import (
    extract_appointment,
    extract_patient,
    extract_payment
)
from data_generator.database import engine
from datetime import datetime
import logging 

logger = logging.getLogger(__name__)

def write_to_staging(df, table_name):
    return df.to_sql(table_name, engine, schema="staging", if_exists="replace", index=False)

def write_rejected(df, table_name, reason):
    df = df.copy()
    df["reject_reason"] = reason
    df["rejected_at"] = datetime.now()
    return df.to_sql(f"{table_name}_rejected", engine, schema="staging", if_exists="replace", index=False)

def stage_patient():
    logger.info("Starting staging for patient table")
    df = extract_patient()
    logger.info(f"Extracted {len(df)} rows from patient table")
    unique_df, duplicate_df = split_duplicate_patients(df)
    clean_df = transform_patient(unique_df)
    logger.info(f"Transformed {len(clean_df)} rows for patient table")
    write_to_staging(clean_df, "patient")
    logger.info(f"Wrote {len(clean_df)} rows to staging.patient")
    write_rejected(duplicate_df, "patient", "duplicate patient (same name, date_of_birth, phone, address)")
    logger.info(f"Wrote {len(duplicate_df)} rows to staging.patient_rejected for duplicates")
    logger.info(f"Staging for patient table completed with {len(clean_df)} valid rows and {len(duplicate_df)} rejected rows")

def stage_appointment():
    logger.info("Starting staging for appointment table")
    df = extract_appointment()
    logger.info(f"Extracted {len(df)} rows from appointment table")
    clean_df = transform_appointment(df)
    logger.info(f"Transformed {len(clean_df)} rows for appointment table")
    valid_df, invalid_df = split_invalid_times(clean_df)
    write_to_staging(valid_df, "appointment")
    logger.info(f"Wrote {len(valid_df)} rows to staging.appointment")
    write_rejected(invalid_df, "appointment", "appointment_time outside 08:00 - 16:30")
    logger.info(f"Wrote {len(invalid_df)} rows to staging.appointment_rejected for invalid times")
    logger.info(f"Staging for appointment table completed with {len(valid_df)} valid rows and {len(invalid_df)} rejected rows")

def stage_payment():
    logger.info("Starting staging for payment table")
    df = extract_payment()
    logger.info(f"Extracted {len(df)} rows from payment table")
    valid_df, invalid_df = split_invalid_payment_dates(df)
    logger.info(f"Split {len(valid_df)} valid rows and {len(invalid_df)} invalid rows for payment table")
    clean_df = transform_payment(valid_df)
    logger.info(f"Transformed {len(clean_df)} rows for payment table")
    write_to_staging(clean_df, "payment")
    logger.info(f"Wrote {len(clean_df)} rows to staging.payment")
    write_rejected(invalid_df, "payment", "payment_date is earlier than issued_date")
    logger.info(f"Wrote {len(invalid_df)} rows to staging.payment_rejected for invalid payment dates")
    logger.info(f"Staging for payment table completed with {len(clean_df)} valid rows and {len(invalid_df)} rejected rows")
    
def stage_all():
    logger.info("Starting staging for all tables")
    stage_patient()
    stage_appointment()
    stage_payment()
    logger.info("Staging for all tables completed")

if __name__ == "__main__":
    stage_all()