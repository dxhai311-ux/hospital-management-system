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

def extract_payment():
    df = pd.read_sql("""
        SELECT 
	        p.payment_id,
	        a.patient_id,
	        d.doctor_id,
	        d.department_id,
	        p.payment_date,
	        i.issued_date,
	        p.payment_amount,
	        p.payment_method
        FROM payment p 
        JOIN invoice i ON p.invoice_id = i.invoice_id
        JOIN medical_record mr ON i.medical_record_id = mr.medical_record_id
        JOIN appointment a ON mr.appointment_id = a.appointment_id
        JOIN doctor d ON d.doctor_id = a.doctor_id
    """, engine)
    return df

if __name__ == "__main__":
    df = extract_payment()
    print(df["payment_id"].is_unique)