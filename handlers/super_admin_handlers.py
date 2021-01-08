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

    async def handle_super_admin_commands(self, event):
        command = event.data.decode('utf-8')
        user_id = event.sender_id
        logger.info(f"Super admin command: {command} from {user_id}")

        if user_id != self.config.super_admin_id:
            return

        if command == "back_to_super_admin_panel":
