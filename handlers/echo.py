from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember

router = Router()


@router.message()
async def process_any_message(message: Message):
    await message.answer(
        "📩 Murojaat yuborish uchun,\n"
        "Botda /start bosing."
    )


@router.message()
async def debug_chat(message: Message):
    print("CHAT_ID:", message.chat.id, "| TITLE:", message.chat.title)
