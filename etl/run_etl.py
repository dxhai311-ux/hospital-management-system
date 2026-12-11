from data_generator.logging_config import setup_logging
from etl.staging import stage_all
from etl.load import load_all
from etl.checks import run_staging_checks, run_reconcile_checks
import logging

logger = logging.getLogger(__name__)

def run_etl():
    try:
        logger.info("Starting ETL process")
        stage_all()
        run_staging_checks()
        load_all()
        run_reconcile_checks()
        logger.info("ETL process completed successfully")
    except Exception:
        logger.exception("ETL process failed")
        raise

if __name__ == "__main__":
    setup_logging()
    run_etl()