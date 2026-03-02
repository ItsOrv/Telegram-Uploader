from config.db_manager import DatabaseManager
from config.logger_config import logger

class BotUtils:
    def __init__(self, bot):
        logger.info("Initializing BotUtils")
        self.bot = bot
        self.db = None
        logger.debug("BotUtils instance created")

    def init_db(self, config):
        try:
