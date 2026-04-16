from aiogram import Bot
from config.config import load_config
from models.postgresql import Database

config = load_config()

bot = Bot(token=config.tg_bot.token)

GROUP_ID = config.group_id
ADMIN_GROUP_ID = config.admin_group_id

db = Database()
