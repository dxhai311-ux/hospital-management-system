from etl.extract import (
    extract_appointment,
    extract_patient,
    extract_payment
)
import datetime

def transform_appointment(df):
    df = df.copy()
    df["appointment_status"] = df["appointment_status"].replace(["Complete", "completed"], "Completed")
    return df

def transform_patient(df):
    df = df.drop(columns=["phone_number", "address"])
    return df

def split_invalid_times(df):
    valid_mask = (datetime.time(8, 0) <= df["appointment_time"]) & (df["appointment_time"] <= datetime.time(16, 30))
    invalid_mask = ~valid_mask
    return df[valid_mask], df[invalid_mask]

def split_duplicate_patients(df):
    duplicate_mask = df.duplicated(subset=["full_name", "date_of_birth", "phone_number", "address"], keep="first")
    unique_mask = ~duplicate_mask
    return df[unique_mask], df[duplicate_mask]

def split_invalid_payment_dates(df):
    valid_mask = df["payment_date"] >= df["issued_date"]
    invalid_mask = ~valid_mask
    return df[valid_mask], df[invalid_mask]

def transform_payment(df):
    df = df.drop(columns=["issued_date"])
    return df

if __name__ == "__main__":
    df = extract_payment()
    valid_df, invalid_df = split_invalid_payment_dates(df)
    print(len(valid_df), len(invalid_df))