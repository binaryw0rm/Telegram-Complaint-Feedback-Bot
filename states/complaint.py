from aiogram.fsm.state import State, StatesGroup

class ComplaintStates(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_studio = State()
    waiting_for_time = State()
    waiting_for_master = State()
    waiting_for_complaint = State()