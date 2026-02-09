from enum import Enum, auto
from config.logger_config import logger

class UserRole(Enum):
    USER = auto()
    ADMIN = auto()
