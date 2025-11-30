from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_studios_keyboard():
    kb = [
        [InlineKeyboardButton(text="Студия Центр", callback_data="studio_центр")],
        [InlineKeyboardButton(text="Студия Север", callback_data="studio_север")],
        [InlineKeyboardButton(text="Студия Юг", callback_data="studio_юг")],
        [InlineKeyboardButton(text="Студия Запад", callback_data="studio_запад")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=kb)

def get_cancel_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Отменить", callback_data="cancel")]
    ])