from telethon import events
from config.logger_config import logger

class HandlerRegistrar:
    def __init__(self, bot, admin_handlers, super_admin_handlers, user_start, start_handlers):
        self.bot = bot
        self.admin_handlers = admin_handlers
