import hashlib
from config.logger_config import logger

class Save:
    def __init__(self, bot, config, db):
        self.bot = bot
        self.config = config
        self.db = db

    async def save_file_to_group(self, message, user_id):
