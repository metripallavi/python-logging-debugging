#from loguru import logger
#logger.info("App started")
#logger.error("Something went wrong")

from loguru import logger

logger.add("app.log", rotation="1 MB", retention="7 days")

logger.info("App started")
logger.error("Something went wrong")