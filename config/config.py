from dataclasses import dataclass
from dotenv import load_dotenv
from .base import getenv


@dataclass
class TelegramBotConfig:
    token: str


@dataclass
class Config:
    tg_bot: TelegramBotConfig
    admin_group_id: int
    group_id: int   


def load_config() -> Config:
    load_dotenv()
    return Config(
        tg_bot=TelegramBotConfig(token=getenv("BOT_TOKEN")),
        admin_group_id=int(getenv("ADMIN_GROUP_ID")),
        group_id=int(getenv("GROUP_ID")),
    )
