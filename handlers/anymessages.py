from aiogram import Router, F
from aiogram.types import Message
from keyboards.keyboards import base, anymessages as faq_kb
from aiogram.enums import ParseMode

router = Router()


# FAQ menu
@router.message(F.text == "📃 Ko'p beriladigan savollar")
async def faq_handler(message: Message):
    await message.answer(
        "Kerakli savolni tanlang 👇",
        reply_markup=faq_kb
    )


# Orqaga
@router.message(F.text == "🔙 Orqaga")
async def back_handler(message: Message):
    await message.answer(
        "Asosiy menyuga qaytdingiz ✅",
        reply_markup=base
    )


# 1
@router.message(F.text == "📌 Kurslar qachon boshlanadi?")
async def answer_1(message: Message):
    await message.answer(
        "<b>📌 Kurslar qachon boshlanadi?</b>\n\n"
        "Kurslar har oy boshida yangi guruh bilan boshlanadi.\n"
        "<i>Joylar cheklangan.</i>",
        parse_mode=ParseMode.HTML
    )


# 2
@router.message(F.text == "💰 To‘lov narxlari qancha?")
async def answer_2(message: Message):
    await message.answer(
        "<b>💰 To‘lov narxlari qancha?</b>\n\n"
        "Kurs narxi oyiga <b>500 000 so‘m</b>.\n"
        "To‘lovni oyma-oy amalga oshirish mumkin.",
        parse_mode=ParseMode.HTML
    )


# 3
@router.message(F.text == "📍 Manzilingiz qayerda?")
async def answer_3(message: Message):
    await message.answer(
        "<b>📍 Manzilimiz:</b>\n\n"
        "Toshkent shahri, Chilonzor tumani.\n"
        "Aniq lokatsiya ro‘yxatdan o‘tgandan so‘ng yuboriladi.",
        parse_mode=ParseMode.HTML
    )


# 4
@router.message(F.text == "⏳ Kurs davomiyligi necha oy?")
async def answer_4(message: Message):
    await message.answer(
        "<b>⏳ Kurs davomiyligi:</b>\n\n"
        "Kurs 4 oy davom etadi.\n"
        "Intensiv format mavjud.",
        parse_mode=ParseMode.HTML
    )


# 5
@router.message(F.text == "👨‍🏫 O‘qituvchilar kimlar?")
async def answer_5(message: Message):
    await message.answer(
        "<b>👨‍🏫 O‘qituvchilar:</b>\n\n"
        "Darslar tajribali amaliyotchi dasturchilar tomonidan o‘tiladi.",
        parse_mode=ParseMode.HTML
    )


# 6
@router.message(F.text == "📝 Qanday ro‘yxatdan o‘tsam bo‘ladi?")
async def answer_6(message: Message):
    await message.answer(
        "<b>📝 Ro‘yxatdan o‘tish:</b>\n\n"
        "Botdagi <b>✍️ Xabar yuborish</b> tugmasini bosib ma’lumot qoldiring.",
        parse_mode=ParseMode.HTML
    )


# 7
@router.message(F.text == "🎓 Sertifikat beriladimi?")
async def answer_7(message: Message):
    await message.answer(
        "<b>🎓 Sertifikat:</b>\n\n"
        "Ha, kursni muvaffaqiyatli tugatganlarga sertifikat beriladi.",
        parse_mode=ParseMode.HTML
    )


# 8
@router.message(F.text == "📞 Bog‘lanish uchun raqam bormi?")
async def answer_8(message: Message):
    await message.answer(
        "<b>📞 Aloqa:</b>\n\n"
        "+998 90 123 45 67",
        parse_mode=ParseMode.HTML
    )


# 9
@router.message(F.text == "🕐 Dars vaqtlari qanday?")
async def answer_9(message: Message):
    await message.answer(
        "<b>🕐 Dars vaqtlari:</b>\n\n"
        "Ertalab: 09:00 – 11:00\n"
        "Kechki: 18:00 – 20:00",
        parse_mode=ParseMode.HTML
    )


# 10
@router.message(F.text == "💻 Online o‘qish imkoni bormi?")
async def answer_10(message: Message):
    await message.answer(
        "<b>💻 Online format:</b>\n\n"
        "Ha, online va offline format mavjud.",
        parse_mode=ParseMode.HTML
    )
