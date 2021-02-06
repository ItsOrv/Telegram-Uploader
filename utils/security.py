from enum import Enum, auto
from config.logger_config import logger

class UserRole(Enum):
    USER = auto()
    ADMIN = auto()
    SUPER_ADMIN = auto()

class SecurityManager:
    def __init__(self, config):
        self.config = config
