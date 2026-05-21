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
        ],
        [
            KeyboardButton(text="🏠 Главное меню")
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
        ],
        [
            KeyboardButton(text="🏠 Главное меню")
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


# МЕНЮ
profile_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍱 Записать блюдо")],
        [KeyboardButton(text="📊 Дневник за день")],
        [KeyboardButton(text="🏠 Главное меню")]
    ],
    resize_keyboard=True
)

# ВСЕГДА ВОЗВРАЩАТЬСЯ В ГЛАВНОЕ МЕНЮ
cancel_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🏠 Главное меню")
        ]
    ],
    resize_keyboard=True
)