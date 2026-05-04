# std_logs.py = basic logging using Python's built-in logging module

import logging

# Configure the root logger
logging.basicConfig(
    level=logging.INFO,                      # show INFO and above
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Log messages with different levels
logging.debug("This is a DEBUG message")       # will NOT show (level is INFO)
logging.info("Application started")            # will show
logging.warning("This is a WARNING message")   # will show
logging.error("This is an ERROR message")      # will show
logging.critical("This is a CRITICAL message") # will show