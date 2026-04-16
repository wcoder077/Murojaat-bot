from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from keyboards.keyboards import base
from states.states import OfferState
from loader import config,bot

GROUP_ID = config.group_id 

router = Router()



@router.message(F.chat.type == "private", Command("taklif"))
async def start_offer(message: Message, state: FSMContext):
    await state.set_state(OfferState.offer)
    await message.answer("📝 Shikoyat yoki taklifingizni yozing 👇")


@router.message(F.chat.type == "private", OfferState.offer)
async def send_offer(message: Message, state: FSMContext):
    username = message.from_user.username or "yo‘q"

    text = (
        "<b>📩 Yangi taklif/shikoyat</b>\n\n"
        f"👤 Fullname: <b>{message.from_user.full_name}</b>\n"
        f"🔗 Username: @{username}\n"
        f"🆔 ID: <code>{message.from_user.id}</code>\n\n"
        f"💬 Xabar:\n<blockquote>{message.text}</blockquote>"
    )

    await message.bot.send_message(GROUP_ID, text, parse_mode="HTML")

    await message.answer(
        "✅ Xabaringiz qabul qilindi.\nTaklif va shikoyatlaringizni inobatga olamiz, tashakkur 🤝",
        reply_markup=base,
    )

    await state.clear()
