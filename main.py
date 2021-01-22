from telethon import TelegramClient
from config.config import Config
from handlers.admin_handlers import AdminHandlers
from handlers.super_admin_handlers import SuperAdminHandlers
from handlers.user_handlers import UserStart
from handlers.start_handlers import StartHandlers
from utils.keyboards import Keyboards
from utils.save import Save
from utils.send import Send
from config.db_manager import DatabaseManager
from config.logger_config import logger
import asyncio

async def main():

async def main():
    bot = TelegramClient(
        'bot_session',
        int(os.getenv('API_ID')),
        os.getenv('API_HASH')
    )
    await bot.start(bot_token=os.getenv('BOT_TOKEN'))
    print("bot started")
    await bot.run_until_disconnected()

asyncio.run(main())
