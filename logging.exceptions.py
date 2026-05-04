from loguru import logger

logger.add("errors.log", rotation="1 MB", retention="7 days")

def divide(a, b):
    logger.info(f"Dividing {a} by {b}")
    return a / b

logger.info("App started")

try:
    result = divide(10, 0)  # this will crash without try/except
    logger.info(f"Result is {result}")
except Exception as e:
    logger.error(f"An error occurred: {e}")