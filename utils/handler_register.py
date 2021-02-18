from telethon import events
from config.logger_config import logger

class HandlerRegistrar:
    def __init__(self, bot, admin_handlers, super_admin_handlers, user_start, start_handlers):
        self.bot = bot
        self.admin_handlers = admin_handlers
        self.super_admin_handlers = super_admin_handlers
        self.user_start = user_start
        self.start_handlers = start_handlers

    def register_handlers(self):
        logger.info("Started registering event handlers")
        try:
            self._register_command_handlers()
            self._register_admin_handlers()
            self._register_super_admin_handlers()
            self._register_user_handlers()
            logger.info("All handlers registered successfully")
        except Exception as e:
            logger.error(f"Error registering handlers: {e}", exc_info=True)
            raise
