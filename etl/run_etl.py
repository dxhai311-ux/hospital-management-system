from data_generator.logging_config import setup_logging
from etl.staging import stage_all
from etl.load import load_all
from etl.checks import run_all_checks
import logging

logger = logging.getLogger(__name__)

def run_etl():
    try:
        logger.info("Starting ETL process")
        stage_all()
        load_all()
        run_all_checks()
        logger.info("ETL process completed successfully")
    except Exception:
        logger.exception("ETL process failed")
        raise

if __name__ == "__main__":
    setup_logging()
    run_etl()