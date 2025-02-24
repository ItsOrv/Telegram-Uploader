from telethon import Button
from config.logger_config import logger

class Keyboards:
    def __init__(self, config):
        self.config = config

    def get_user_buttons(self):
        return [
            [Button.inline("درخواست آپلود فایل", b"request_upload_file")],
            [Button.inline("پشتیبانی", b"support")]
