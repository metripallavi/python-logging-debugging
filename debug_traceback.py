# debug_traceback.py = read a file, log steps, and handle errors

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def read_file(path: str) -> str:
    logging.info(f"Trying to read file: {path}")
    with open(path, "r") as f:
        data = f.read()
    logging.info("Successfully read file")
    return data

logging.info("App started")

try:
    content = read_file("data.txt")   # file that probably does NOT exist yet
    logging.info(f"File content length: {len(content)}")
except FileNotFoundError as e:
    logging.error(f"File not found: {e}")
except Exception as e:
    logging.error(f"Unexpected error: {e}")