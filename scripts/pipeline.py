import logging
from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_raw, load_processed, log_pipeline
from scripts.validate import validate_data
import time

start = time.time()
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("Pipeline started")

        raw_data = extract_data()

        validate_data(raw_data)

        load_raw(raw_data)

        transformed = transform_data(raw_data)

        load_processed(transformed)

        log_pipeline("SUCCESS", 1)

        logging.info("Pipeline completed successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        log_pipeline("FAILED", 0, str(e))
        
    end = time.time()
    logging.info(f"Execution time: {end - start}")