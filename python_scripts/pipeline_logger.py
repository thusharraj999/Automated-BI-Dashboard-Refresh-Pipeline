import logging
import os

os.makedirs("output", exist_ok=True)

logging.basicConfig(
    filename="output/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

def log_info(message):
    logging.info(message)

def log_error(message):
    logging.error(message)