from etl.extract import (
    extract_appointment,
    extract_patient
)
import datetime

def transform_appointment(df):
    df = df.copy()
    df["appointment_status"] = df["appointment_status"].replace(["Complete", "completed"], "Completed")
    return df

def transform_patient(df):
    df = df.drop_duplicates(subset=["full_name", "date_of_birth", "phone_number", "address"], keep="first")
    df = df.drop(columns=["phone_number", "address"])
    return df

def split_invalid_times(df):
    valid_mask = (datetime.time(8, 0) <= df["appointment_time"]) & (df["appointment_time"] <= datetime.time(16, 30))
    invalid_mask = ~valid_mask
    return df[valid_mask], df[invalid_mask]

if __name__ == "__main__":
    df = extract_appointment()
    clean_df = transform_appointment(df)
    valid_df, invalid_df = split_invalid_times(clean_df)
    print(len(valid_df), len(invalid_df))