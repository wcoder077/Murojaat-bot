from aiogram.fsm.state import StatesGroup, State


class Form(StatesGroup):
    first_name = State()
    last_name = State()
    age = State()
    phone_number = State()
    send_message = State()


class OfferState(StatesGroup):
    offer = State()
