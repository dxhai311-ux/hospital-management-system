from data_generator.logging_config import setup_logging
from etl.staging import stage_all
from etl.load import load_all
from etl.checks import run_all_checks

def run_etl():
    stage_all()
    load_all()
    run_all_checks()

if __name__ == "__main__":
    setup_logging()
    run_etl()