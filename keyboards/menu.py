from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)

# КНОПКИ ЦЕЛИ
goal_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="💪 Набор"),
            KeyboardButton(text="🔥 Похудение")
        ]
    ],
    resize_keyboard=True
)

# КНОПКИ ПОЛА
gender_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👨 Мужчина"),
            KeyboardButton(text="👩 Женщина")
        ]
    ],
    resize_keyboard=True
)

# ГЛАВНОЕ МЕНЮ
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Рассчитать КБЖУ")],
        [KeyboardButton(text="🍽 Получить меню")],
        [KeyboardButton(text="👤 Мой профиль")],
    ],
    resize_keyboard=True
)


goal_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🔥 Похудение"),
            KeyboardButton(text="💪 Набор")
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

gender_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👨 Мужчина"),
            KeyboardButton(text="👩 Женщина")
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)


# МЕНЮ МОЙ ПРОФИЛЬ
profile_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍱 Записать блюдо")],
        [KeyboardButton(text="📊 Дневник за день")],
        [KeyboardButton(text="🏠 Главное меню")]
    ],
    resize_keyboard=True
)