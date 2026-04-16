from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.keyboards import base, back_again
from aiogram.fsm.context import FSMContext
from states.states import Form

router: Router = Router()


@router.message(Command("start"))
async def start_f(message: Message, state: FSMContext):
    await state.clear()
    await message.reply(
        "👋 Assalomu alaykum!\n\n"
        "Ushbu bot orqali murojaatingizni yuborishingiz mumkin.\n"
        "Yozgan xabaringiz ko‘rib chiqiladi va tez orada javob beriladi.\n\n"
        "Murojaat yuborish uchun quyidagi tugmani bosing 👇",
        reply_markup=base,
    )
