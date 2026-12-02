from etl.staging import stage_all
from etl.load import load_all

def run_etl():
    stage_all()
    load_all()

if __name__ == "__main__":
    run_etl()