from pathlib import Path
from data_generator.database import engine
import pandas as pd
import logging
from data_generator.logging_config import setup_logging

logger = logging.getLogger(__name__)

SQL_DIR = Path("sql/checks")
CHECKS = [
    "reconcile_appointment",
    "reconcile_patient",
    "reconcile_doctor",
    "reconcile_department",
    "reconcile_payment",
    "reconcile_payment_amount"
]

def run_check(name):
    sql = (SQL_DIR / f"{name}.sql").read_text(encoding="utf-8")
    with engine.begin() as connection:
        df = pd.read_sql(sql, connection)
    return df.loc[0, "is_match"]

def run_all_checks():
    logger.info("Starting reconciliation checks")
    for name in CHECKS:
        check = run_check(name)
        if check == True:
            logger.info(f"Check {name} passed")
        else:
            logger.error(f"Check {name} failed")
            raise ValueError(f"Check {name} failed")
    logger.info("All reconciliation checks passed")

if __name__ == "__main__":
    setup_logging()
    run_all_checks()