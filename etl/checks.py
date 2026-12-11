from pathlib import Path
from data_generator.database import engine
import pandas as pd
import logging
from data_generator.logging_config import setup_logging

logger = logging.getLogger(__name__)

SQL_DIR = Path("sql/checks")
RECONCILE_CHECKS = [
    "reconcile_appointment",
    "reconcile_patient",
    "reconcile_doctor",
    "reconcile_department",
    "reconcile_payment",
    "reconcile_payment_amount"
]

STAGING_CHECKS = [
    "staging_payment_no_duplicates",
    "staging_payment_no_negative_amount",
    "staging_patient_no_duplicates",
    "staging_appointment_no_duplicates",
    "staging_appointment_valid_times"
]

def run_check(name):
    sql = (SQL_DIR / f"{name}.sql").read_text(encoding="utf-8")
    with engine.begin() as connection:
        df = pd.read_sql(sql, connection)
    return df.loc[0, "is_match"]

def run_all_checks(names, label):
    logger.info(f"Starting {label} checks")
    for name in names:
        check = run_check(name)
        if check == True:
            logger.info(f"Check {name} passed")
        else:
            logger.error(f"Check {name} failed")
            raise ValueError(f"Check {name} failed")
    logger.info(f"All {label} checks passed")

def run_staging_checks():
    run_all_checks(STAGING_CHECKS, "staging")

def run_reconcile_checks():
    run_all_checks(RECONCILE_CHECKS, "reconciliation")

if __name__ == "__main__":
    setup_logging()
    run_staging_checks()