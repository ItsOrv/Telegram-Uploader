from telethon import events, Button
from config.logger_config import logger
from utils.keyboards import Keyboards

class AdminHandlers:
    def __init__(self, bot, config, db):
        self.bot = bot
        self.config = config
        self.db = db
        self.keyboards = Keyboards(config)
