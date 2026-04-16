from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.enums import ChatType, ParseMode
from aiogram.exceptions import TelegramBadRequest, TelegramMigrateToChat
from datetime import timedelta
from keyboards.keyboards import back_again, base, phone_keyboard
from states.states import Form
from loader import bot, config

router = Router()
ADMIN_GROUP_ID = int(config.admin_group_id)


@router.message(F.chat.type == ChatType.PRIVATE, F.text == "⬅️Orqaga")
async def back_procces(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(text="qaytdi", reply_markup=base)


@router.message(F.chat.type == ChatType.PRIVATE, F.text == "🔄 Qayta kiritish")
async def back_process(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(Form.first_name)

    await message.answer("Jarayon boshidan boshlandi ✅\n\nIsmingizni kiriting 👇")


def normalize_phone(message: Message) -> str:
    if message.contact and message.contact.phone_number:
        return message.contact.phone_number
    return (message.text or "").strip()


# ✅ Faqat private’da boshlansin
@router.message(F.chat.type == ChatType.PRIVATE, F.text == "✍️Xabar yuborish")
async def start_form(message: Message, state: FSMContext):
    await message.answer("Ismingizni kiriting 👇", reply_markup=back_again)
    await state.set_state(Form.first_name)


@router.message(F.chat.type == ChatType.PRIVATE, Form.first_name)
async def step_last_name(message: Message, state: FSMContext):
    if not (message.text and message.text.isalpha()):
        return await message.answer(
            "Ism faqat harflardan iborat bo‘lsin. Namuna: Bahodir 👇"
        )

    await state.update_data(first_name=message.text.strip())
    await message.answer("Familiyangizni kiriting 👇")
    await state.set_state(Form.last_name)


@router.message(F.chat.type == ChatType.PRIVATE, Form.last_name)
async def step_age(message: Message, state: FSMContext):
    if not (message.text and message.text.isalpha()):
        return await message.answer(
            "Familiya faqat harflardan iborat bo‘lsin. Namuna: Karimov 👇"
        )

    await state.update_data(last_name=message.text.strip())
    await message.answer("Yoshingizni kiriting 👇")
    await state.set_state(Form.age)


@router.message(F.chat.type == ChatType.PRIVATE, Form.age)
async def step_phone(message: Message, state: FSMContext):
    if not (message.text and message.text.isdigit()):
        return await message.answer(
            "Yosh faqat sonlardan iborat bo'lsin. Namuna: 22 👇"
        )

    await state.update_data(age=int(message.text))
    await message.answer(
        "Telefon raqamingizni yuboring 👇", reply_markup=phone_keyboard
    )
    await state.set_state(Form.phone_number)


@router.message(F.chat.type == ChatType.PRIVATE, Form.phone_number)
async def step_message(message: Message, state: FSMContext):
    phone_number = normalize_phone(message)
    if len(phone_number) < 7:
        return await message.answer(
            "Telefon raqam noto‘g‘ri ko‘rinyapti. Qayta yuboring 👇"
        )

    await state.update_data(phone_number=phone_number)
    await message.answer(
        "Endi xabaringizni kiriting 👇",
        reply_markup=ReplyKeyboardRemove(),
    )
    await state.set_state(Form.send_message)


@router.message(F.chat.type == ChatType.PRIVATE, Form.send_message)
async def finish(message: Message, state: FSMContext):
    await state.update_data(send_message=message.text)
    data = await state.get_data()

    # UTC +5 (O'zbekiston vaqti)
    sent_time = message.date + timedelta(hours=5)
    formatted_time = sent_time.strftime("%d.%m.%Y %H:%M")

    # Userga ko‘rsatish
    user_text = (
        "📋 <b>Murojaatingiz qabul qilindi</b>\n\n"
        f"👤 <b>Ism:</b> {data['first_name']}\n"
        f"👤 <b>Familiya:</b> {data['last_name']}\n"
        f"🎂 <b>Yosh:</b> {data['age']}\n"
        f"📞 <b>Telefon:</b> <code>{data['phone_number']}</code>\n\n"
        "📝 <b>Xabaringiz:</b>\n"
        f"{data['send_message']}\n\n"
        "✅ Tez orada siz bilan bog‘lanamiz."
    )

    await message.answer(user_text, reply_markup=base, parse_mode=ParseMode.HTML)

    # Guruhga yuborish
    group_text = (
        "📩 <b>Yangi murojaat</b>\n\n"
        f"🕒 Vaqt: <b>{formatted_time}</b>\n\n"
        f"👤 Ism: <b>{data['first_name']}</b>\n"
        f"👤 Familiya: <b>{data['last_name']}</b>\n"
        f"🎂 Yosh: <b>{data['age']}</b>\n"
        f"📞 Tel: <code>{data['phone_number']}</code>\n\n"
        f"💬 Murojaat:\n<blockquote>{data["send_message"]}</blockquote>\n\n"
        f"🆔 User ID: <code>{message.from_user.id}</code>\n"
        f"🔗 Username: @{message.from_user.username or 'yo‘q'}"
    )

    try:
        await bot.send_message(ADMIN_GROUP_ID, group_text, parse_mode=ParseMode.HTML)

    except TelegramMigrateToChat as e:
        new_id = e.migrate_to_chat_id
        await bot.send_message(new_id, group_text, parse_mode=ParseMode.HTML)
    except TelegramBadRequest as e:
        await message.answer(f"⚠️ Guruhga yuborilmadi: {e}")

    await state.clear()
