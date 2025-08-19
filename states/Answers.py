from aiogram.fsm.state import State, StatesGroup

class answering(StatesGroup):
    payload = State()
    savol = State()