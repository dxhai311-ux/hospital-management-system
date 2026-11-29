from etl.extract import (
    extract_appointment,
    extract_patient
)

def transform_appointment(df):
    df = df.copy()
    df["appointment_status"] = df["appointment_status"].replace(["Complete", "completed"], "Completed")
    return df

def transform_patient(df):
    df = df.drop_duplicates(subset=["full_name", "date_of_birth", "phone_number", "address"], keep="first")
    df = df.drop(columns=["phone_number", "address"])
    return df

if __name__ == "__main__":
    df = extract_patient()
    clean_df = transform_patient(df)
    print(clean_df.shape)
    print(clean_df.head())