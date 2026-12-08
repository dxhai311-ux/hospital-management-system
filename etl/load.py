from pathlib import Path
from data_generator.database import engine
from sqlalchemy import text
import logging

logger = logging.getLogger(__name__)

SQL_DIR = Path("sql/etl")
LOADS = [
    "load_dim_department",
    "load_dim_doctor",
    "load_dim_patient",
    "load_dim_date",
    "remove_rejected_fact_appointment",
    "load_fact_appointment",
    "remove_rejected_fact_revenue",
    "load_fact_revenue"
]

def run_load(name):
    sql = (SQL_DIR / f"{name}.sql").read_text(encoding="utf-8")
    with engine.begin() as connection:
        connection.execute(text(sql))

def load_all():
    logger.info("Starting all loads")
    for name in LOADS:
        logger.info(f"Running load: {name}")
        run_load(name)
        logger.info(f"Load {name} completed")
    logger.info("All loads completed")

if __name__ == "__main__":
    load_all()