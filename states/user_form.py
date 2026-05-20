from aiogram.fsm.state import State, StatesGroup


class UserForm(StatesGroup):
    goal = State()
    gender = State()
    age = State()
    height = State()
    weight = State()
    target_weight = State()
    target_months = State()
    workouts = State()
    steps = State()
    food_entry = State()
    allowed_foods = State()
    forbidden_foods = State()