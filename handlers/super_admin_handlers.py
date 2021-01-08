from telethon import events, Button
from config.logger_config import logger
from utils.keyboards import Keyboards

class SuperAdminHandlers:
    def __init__(self, bot, config, admin_handlers, db):
        self.bot = bot
        self.config = config
        self.admin_handlers = admin_handlers
        self.db = db
        self.keyboards = Keyboards(config)
