from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from states.complaint import ComplaintStates
from keyboards.inline import get_studios_keyboard, get_cancel_keyboard
from config import ADMIN_ID
import re

router = Router()

@router.callback_query(F.data == "start_complaint")
async def start_complaint(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Пожалуйста, введите ваше имя:", reply_markup=get_cancel_keyboard())
    await state.set_state(ComplaintStates.waiting_for_name)
    await call.answer()

@router.message(ComplaintStates.waiting_for_name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text.strip())
    await message.answer("Введите ваш номер телефона (например: +79991234567):", reply_markup=get_cancel_keyboard())
    await state.set_state(ComplaintStates.waiting_for_phone)

@router.message(ComplaintStates.waiting_for_phone)
async def get_phone(message: Message, state: FSMContext):
    phone = message.text.strip()
    if not re.match(r"^\+?\d{10,15}$", phone.replace(" ", "").replace("-", "")):
        await message.answer("Некорректный номер. Пример: +79991234567")
        return
    await state.update_data(phone=phone)
    await message.answer("Выберите студию:", reply_markup=get_studios_keyboard())
    await state.set_state(ComplaintStates.waiting_for_studio)

@router.callback_query(ComplaintStates.waiting_for_studio)
async def get_studio(call: CallbackQuery, state: FSMContext):
    studios = {
        "studio_центр": "Студия Центр",
        "studio_север": "Студия Север",
        "studio_юг": "Студия Юг",
        "studio_запад": "Студия Запад",
    }
    studio = studios.get(call.data)
    if not studio:
        await call.answer("Ошибка", show_alert=True)
        return
    await state.update_data(studio=studio)
    await call.message.edit_text(f"Выбрана: {studio}\n\nКогда вы были у нас? (дата и время)", reply_markup=get_cancel_keyboard())
    await state.set_state(ComplaintStates.waiting_for_time)
    await call.answer()

@router.message(ComplaintStates.waiting_for_time)
async def get_time(message: Message, state: FSMContext):
    await state.update_data(visit_time=message.text.strip())
    await message.answer("Имя мастера (или «не помню»):", reply_markup=get_cancel_keyboard())
    await state.set_state(ComplaintStates.waiting_for_master)

@router.message(ComplaintStates.waiting_for_master)
async def get_master(message: Message, state: FSMContext):
    await state.update_data(master=message.text.strip())
    await message.answer("Опишите вашу жалобу или отзыв:", reply_markup=get_cancel_keyboard())
    await state.set_state(ComplaintStates.waiting_for_complaint)

@router.message(ComplaintStates.waiting_for_complaint)
async def get_complaint(message: Message, state: FSMContext):
    await state.update_data(complaint_text=message.text.strip())
    data = await state.get_data()

    text = (
        "НОВАЯ ЖАЛОБА\n\n"
        f"Имя: {data['name']}\n"
        f"Телефон: {data['phone']}\n"
        f"Студия: {data['studio']}\n"
        f"Время визита: {data['visit_time']}\n"
        f"Мастер: {data['master']}\n\n"
        f"Текст:\n{data['complaint_text']}\n\n"
        f"ID: {message.from_user.id}\n"
        f"Username: @{message.from_user.username or 'нет'}"
    )

    try:
        await message.bot.send_message(ADMIN_ID, text)
        await message.answer("Спасибо! Жалоба отправлена. Мы свяжемся с вами в ближайшее время.")
    except Exception as e:
        await message.answer("Ошибка отправки. Попробуйте позже.")
        print("Ошибка отправки админу:", e)

    await state.clear()

@router.callback_query(F.data == "cancel")
async def cancel(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text("Жалоба отменена.")
    await call.answer()