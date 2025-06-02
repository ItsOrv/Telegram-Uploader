from telethon.tl.functions.channels import GetParticipantRequest
from telethon.tl.types import ChannelParticipant
from config.logger_config import logger

async def check_channel_membership(bot, user_id, channel_id):
    try:
