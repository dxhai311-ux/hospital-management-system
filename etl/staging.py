from etl.transform import (
    transform_appointment, 
    transform_patient
)
from etl.extract import (
    extract_appointment,
    extract_patient
)
from data_generator.database import engine

STAGE = {
    "appointment": (extract_appointment, transform_appointment),
    "patient": (extract_patient, transform_patient)
}

def write_to_staging(df, table_name):
    return df.to_sql(table_name, engine, schema="staging", if_exists="replace", index=False)

if __name__ == "__main__":
    for table_name, (extract_fn, transform_fn) in STAGE.items():
        df = extract_fn()
        clean_df = transform_fn(df)
        write_to_staging(clean_df, table_name)