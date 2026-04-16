from aiogram.types import (
        ReplyKeyboardMarkup,
        KeyboardButton,
        InlineKeyboardMarkup,
        InlineKeyboardButton,
    )


base = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="✍️Xabar yuborish")],
            [KeyboardButton(text="📃 Ko'p beriladigan savollar")],
        ],
        resize_keyboard=True,
    )

back_again = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="⬅️Orqaga")],
            [KeyboardButton(text="🔄 Qayta kiritish")],
        ],
        resize_keyboard=True,
    )
phone_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Telefon raqamni yuborish 📞", request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

anymessages = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📌 Kurslar qachon boshlanadi?"),
            KeyboardButton(text="💰 To‘lov narxlari qancha?")
        ],
        [
            KeyboardButton(text="📍 Manzilingiz qayerda?"),
            KeyboardButton(text="⏳ Kurs davomiyligi necha oy?")
        ],
        [
            KeyboardButton(text="👨‍🏫 O‘qituvchilar kimlar?"),
            KeyboardButton(text="📝 Qanday ro‘yxatdan o‘tsam bo‘ladi?")
        ],
        [
            KeyboardButton(text="🎓 Sertifikat beriladimi?"),
            KeyboardButton(text="📞 Bog‘lanish uchun raqam bormi?")
        ],
        [
            KeyboardButton(text="🕐 Dars vaqtlari qanday?"),
            KeyboardButton(text="💻 Online o‘qish imkoni bormi?")
        ],
        [KeyboardButton(text="🔙 Orqaga")],
    ],
    resize_keyboard=True,
)

