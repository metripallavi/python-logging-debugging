# std_logs_file.py = write logs to a file using Python's logging module

import logging

# Configure logging to write into a file
logging.basicConfig(
    level=logging.INFO,                           # log INFO and above
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="std_app.log",                       # log file name
    filemode="a",                                 # append to the file ("w" would overwrite)
)

logging.info("Application started")
logging.warning("This log goes into std_app.log file")
logging.error("This is an error message")