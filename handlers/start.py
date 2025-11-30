# handlers/start.py
from aiogram import Router
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Оставить жалобу / отзыв", callback_data="start_complaint")]
    ])

    await message.answer(
        "Здравствуйте!\n\n"
        "Вы можете оставить жалобу или отзыв о посещении нашей студии.\n"
        "Нажмите кнопку ниже, чтобы начать.",
        reply_markup=kb
    )