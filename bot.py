import asyncio
import logging

from aiogram import Dispatcher

from handlers import start, send_message, anymessages, offers, echo
from aiogram.fsm.storage.memory import MemoryStorage

from loader import bot, db

logger = logging.getLogger(__name__)


async def main():
    logging.basicConfig(
        level=logging.INFO,
    )

    logger.info("Starting bot")

    dp = Dispatcher(storage=MemoryStorage())

    dp.include_routers(
        start.router,
        send_message.router,
        anymessages.router,
        offers.router,
        echo.router,
    )

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped")
