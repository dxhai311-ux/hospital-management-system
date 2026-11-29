from data_generator.database import engine
import pandas as pd

def extract_appointment():
    df = pd.read_sql("""
        SELECT  a.appointment_id,
                a.patient_id, 
                a.doctor_id,
                d.department_id,
                a.appointment_date,
                a.appointment_time,
                a.appointment_status,
                a.room_id
        FROM appointment a 
        JOIN doctor d ON a.doctor_id = d.doctor_id
    """, engine)
    return df

def extract_patient():
    df = pd.read_sql("""
        SELECT  patient_id,
                full_name, 
                phone_number,
                date_of_birth,
                gender, 
                address
        FROM patient
    """, engine)
    return df

if __name__ == "__main__":
    df = extract_patient()
    print(df.shape)
    print(df.head())