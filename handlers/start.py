from aiogram.filters import StateFilter

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardRemove
)

from aiogram.fsm.context import FSMContext

from keyboards.menu import (
    main_menu,
    goal_keyboard,
    gender_keyboard,
    profile_menu,
    cancel_keyboard
)

from states.user_form import UserForm

from database import (
    save_user,
    get_user,
    add_food_entry,
    get_today_food_entries,
    delete_food_entry
)

from datetime import date

from ai_menu import generate_menu, analyze_food

from aiogram.types import FSInputFile

router = Router()

users_data = {}

def get_number(text):
    try:
        return int(text)
    except:
        return None


router = Router()


@router.message(
    StateFilter("*"),
    lambda message: "Главное меню" in message.text
)
async def back_to_main_menu(message: Message, state: FSMContext):

    await state.clear()

    await message.answer(
        "🏠 Главное меню",
        reply_markup=main_menu
    )


# START
from aiogram.filters import CommandStart

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):

    await state.clear()

    text = """
    👋 Добро пожаловать в Fitness AI

    Твой AI-помощник для питания, формы и прогресса.

    Что умеет бот:

    🥗 Считает КБЖУ и калории
    Просто отправь блюдо или описание еды.

    🤖 Генерирует меню под твою цель
    Похудение, набор массы или поддержание.

    📊 Ведёт дневник питания
    Следит за калориями и прогрессом.

    💪 Помогает достигать цели
    Учитывает твои параметры и образ жизни.

    🧠 AI-коуч
    Даёт рекомендации по питанию и форме.

    ⚡ Всё быстро, удобно и в одном месте.

    Нажми кнопку ниже, чтобы начать 👇
    """

    await message.answer(
        text,
        reply_markup=main_menu
    )


@router.message(lambda message: "Рассчитать КБЖУ" in message.text)
async def kbju_start(message: Message, state: FSMContext):

    await message.answer(
    "Сначала выбири цель:",
    reply_markup=goal_keyboard
    )

    await state.set_state(UserForm.goal)


# ЦЕЛЬ
@router.message(UserForm.goal)
async def get_goal(message: Message, state: FSMContext):

    if "Набор" in message.text:
        goal = "Набор"
    else:
        goal = "Похудение"

    await state.update_data(goal=goal)

    await message.answer(
    "Теперь выбери пол:",
    reply_markup=gender_keyboard
    )

    await state.set_state(UserForm.gender)


# ПОЛ
@router.message(UserForm.gender)
async def get_gender(message: Message, state: FSMContext):

    if "Мужчина" in message.text:
        gender = "мужчина"
    else:
        gender = "женщина"

    await state.update_data(gender=gender)

    await message.answer(
    "Сколько тебе лет?",
    reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.age)


# ВОЗРАСТ
@router.message(UserForm.age)
async def get_age(message: Message, state: FSMContext):

    age = get_number(message.text)

    if age is None:
        await message.answer("Введите возраст числом 😊")
        return

    await state.update_data(age=age)

    await message.answer(
        "Укажи рост в сантиметрах, например: 175",
        reply_markup=ReplyKeyboardRemove()
    )   

    await state.set_state(UserForm.height)


# РОСТ
@router.message(UserForm.height)
async def get_height(message: Message, state: FSMContext):

    height = get_number(message.text)

    if height is None:
        await message.answer("Введите рост числом 😊")
        return

    await state.update_data(height=height)

    await message.answer(
        "Укажи текущий вес в килограммах, например: 110",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.weight)

# МОй ВЕС
@router.message(UserForm.weight)
async def get_weight(message: Message, state: FSMContext):

    weight = get_number(message.text)

    if weight is None:
        await message.answer("Введите вес числом 😊")
        return

    await state.update_data(weight=weight)

    await message.answer(
        "Укажи желаемый вес в килограммах, например: 80",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.target_weight)

# ЖЕЛАЕМЫЕ ВЕС
@router.message(UserForm.target_weight)
async def get_target_weight(message: Message, state: FSMContext):

    target_weight = get_number(message.text)

    if target_weight is None:
        await message.answer("Введите желаемый вес числом 😊")
        return

    await state.update_data(target_weight=target_weight)

    await message.answer(
        "За сколько месяцев хочешь достичь цели? Например: 3",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.target_months)


# КОЛИЧЕСТВО МЕСЯЦЕВ К ЦЕЛИ
@router.message(UserForm.target_months)
async def get_target_months(message: Message, state: FSMContext):

    target_months = get_number(message.text)

    if target_months is None:
        await message.answer("Введите количество месяцев числом 😊")
        return

    if target_months <= 0:
        await message.answer("Количество месяцев должно быть больше 0 😊")
        return

    await state.update_data(target_months=target_months)

    await message.answer(
        "Сколько тренировок в неделю? Например: 3",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.workouts)


# ТРЕНИРОВКИ
@router.message(UserForm.workouts)
async def get_workouts(message: Message, state: FSMContext):

    workouts = get_number(message.text)

    if workouts is None:
        await message.answer(
            "Введите количество тренировок числом 😊"
        )
        return

    await state.update_data(workouts=workouts)

    await message.answer(
        "Сколько шагов в день в среднем? Например: 8000",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(UserForm.steps)


# ФИНАЛ
@router.message(UserForm.steps)
async def finish(message: Message, state: FSMContext):

    steps = get_number(message.text)

    if steps is None:
        await message.answer(
            "Введите количество шагов числом 😊"
        )
        return

    await state.update_data(
        steps=steps
    )

    data = await state.get_data()

    name = message.from_user.first_name
    goal = data["goal"]
    gender = data["gender"]
    age = data["age"]
    height = data["height"]
    weight = data["weight"]
    target_weight = data["target_weight"]
    target_months = data["target_months"]
    workouts = data["workouts"]
    steps = data["steps"]

    # BMR — базовый обмен
    if gender == "мужчина":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161


    # Активность по тренировкам
    if workouts == 0:
        workout_activity = 1.2
    elif workouts <= 2:
        workout_activity = 1.35
    elif workouts <= 4:
        workout_activity = 1.5
    else:
        workout_activity = 1.65


    # Дополнительная активность по шагам
    if steps < 4000:
        steps_bonus = 0
    elif steps < 8000:
        steps_bonus = 0.05
    elif steps < 12000:
        steps_bonus = 0.1
    else:
        steps_bonus = 0.15


    activity = workout_activity + steps_bonus

    # Калории для поддержания веса
    maintenance_calories = bmr * activity


    # Расчёт цели по сроку
    weeks = target_months * 4
    weight_difference = target_weight - weight
    kg_per_week = weight_difference / weeks

    # 1 кг веса ≈ 7700 ккал
    daily_calorie_change = (kg_per_week * 7700) / 7


    # Ограничения безопасности
    if goal == "похудеть":
        # дефицит не больше 25%
        max_deficit = maintenance_calories * 0.25

        if daily_calorie_change < -max_deficit:
            daily_calorie_change = -max_deficit

    elif goal == "набрать массу":
        # профицит не больше 15%
        max_surplus = maintenance_calories * 0.15

        if daily_calorie_change > max_surplus:
            daily_calorie_change = max_surplus


    calories = maintenance_calories + daily_calorie_change


    # Белки
    if goal == "набрать массу":
        proteins = weight * 1.8
    else:
        proteins = weight * 2.0


    # Жиры
    fats = weight * 0.8


    # Углеводы
    carbs = (calories - (proteins * 4 + fats * 9)) / 4


    # Защита от отрицательных углеводов
    if carbs < 0:
        carbs = 0

    users_data[message.from_user.id] = {
     "goal": goal,
     "gender": gender,
     "age": age,
     "height": height,
     "weight": weight,
     "target_weight": target_weight,
     "target_months": target_months,
     "workouts": workouts,
     "steps": steps,
     "calories": int(calories),
     "proteins": int(proteins),
     "fats": int(fats),
     "carbs": int(carbs)
    }

    save_user({
     "user_id": message.from_user.id,
     "name": message.from_user.first_name,
     "goal": goal,
     "gender": gender,
     "age": age,
     "height": height,
     "weight": weight,
     "target_weight": target_weight,
     "target_months": target_months,
     "workouts": workouts,
     "steps": steps,
     "calories": int(calories),
     "proteins": int(proteins),
     "fats": int(fats),
     "carbs": int(carbs)
    })

    result = (
        f"Готово! 👍\n\n"
        f"{name}, учитывая твои показатели и цель {goal}, "
        f"твой ежедневный рацион должен выглядеть так:\n\n"
        f"🔥 Калории: {int(calories)} ккал\n"
        f"🥩 Белки: {int(proteins)} г\n"
        f"🥑 Жиры: {int(fats)} г\n"
        f"🍞 Углеводы: {int(carbs)} г\n\n"
        f"Если хочешь попробовать меню именно с твоим КБЖУ 👇"
    )

    await message.answer(
    result,
    reply_markup=main_menu
    )

    await state.clear()


# МОЙ ПРОФИЛЬ
@router.message(lambda message: "Мой профиль" in message.text)
async def profile(message: Message):

    user = get_user(message.from_user.id)

    if not user:
        await message.answer(
            "У тебя пока нет сохранённых данных 😢\n\n"
            "Сначала рассчитай КБЖУ."
        )
        return

    name = user[1]
    goal = user[2]
    gender = user[3]
    age = user[4]
    height = user[5]
    weight = user[6]
    target_weight = user[7]
    target_months = user[8]
    workouts = user[9]
    steps = user[10]
    calories = user[11]
    proteins = user[12]
    fats = user[13]
    carbs = user[14]


    text = (
    f"👤 Твой профиль\n\n"

    f"🎯 Цель: {goal}\n"
    f"🚻 Пол: {gender}\n"
    f"🎂 Возраст: {age}\n"
    f"📏 Рост: {height} см\n"
    f"⚖️ Текущий вес: {weight} кг\n"
    f"🎯 Желаемый вес: {target_weight} кг\n"
    f"⏳ Срок: {target_months} мес.\n"
    f"🏋️ Тренировок: {workouts}\n"
    f"👣 Шагов: {steps}\n\n"

    f"🔥 Калории: {calories} ккал\n"
    f"🥩 Белки: {proteins} г\n"
    f"🥑 Жиры: {fats} г\n"
    f"🍞 Углеводы: {carbs} г"
    )

    await message.answer(
    text,
    reply_markup=profile_menu
)

# ГЛАВНОЕ МЕНЮ
@router.message(lambda message: "Главное меню" in message.text)
async def back_to_main_menu(message: Message):

    await message.answer(
        "🏠 Главное меню",
        reply_markup=main_menu
    )

# ПОЛУЧИТЬ МЕНЮ
@router.message(lambda message: message.text == "🍽 Получить меню")
async def get_menu(message: Message, state: FSMContext):

    user = get_user(message.from_user.id)

    if not user:
        await message.answer("Сначала рассчитай КБЖУ 😊")
        return

    await state.update_data(user=user)

    await message.answer(
        "Какие продукты можно использовать?\n\n"
        "Например: курица, рис, яйца, творог, овощи\n\n"
        "Если без разницы — напиши: любые"
    )

    await state.set_state(UserForm.allowed_foods)


@router.message(UserForm.allowed_foods)
async def get_allowed_foods(message: Message, state: FSMContext):

    await state.update_data(
        allowed_foods=message.text
    )

    await message.answer(
        "Какие продукты нельзя использовать?\n\n"
        "Например: молоко, свинина, рыба, орехи\n\n"
        "Если запретов нет — напиши: нет"
    )

    await state.set_state(UserForm.forbidden_foods)


@router.message(UserForm.forbidden_foods)
async def get_forbidden_foods(message: Message, state: FSMContext):

    await state.update_data(
        forbidden_foods=message.text
    )

    data = await state.get_data()

    user = data["user"]

    calories = user[11]
    proteins = user[12]
    fats = user[13]
    carbs = user[14]
    weight = user[6]
    goal = user[2]

    allowed_foods = data["allowed_foods"]
    forbidden_foods = data["forbidden_foods"]

    await message.answer("⏳ Генерирую меню под твоё КБЖУ...")

    menu = generate_menu(
        goal,
        calories,
        proteins,
        fats,
        carbs,
        allowed_foods,
        forbidden_foods
    )

    await message.answer(menu)

    await state.clear()


# ЗАПИСАТЬ БЛЮДО
@router.message(lambda message: message.text == "🍱 Записать блюдо")
async def start_food_entry(message: Message, state: FSMContext):

    await message.answer(
    "Напиши, что ты съел 🍽\n\n"
    "Например:\n"
    "2 яйца, овсянка 80 г, банан\n\n"
    "Я сам посчитаю КБЖУ и запишу в дневник."
    )

    await state.set_state(UserForm.food_entry)

@router.message(UserForm.food_entry)
async def save_food_entry(message: Message, state: FSMContext):

    await message.answer("⏳ Считаю КБЖУ блюда...")

    try:
        food = analyze_food(message.text)

        food_name = food["food_name"]
        calories = int(food["calories"])
        proteins = int(food["proteins"])
        fats = int(food["fats"])
        carbs = int(food["carbs"])

    except Exception as error:
        await message.answer(f"Ошибка: {error}")
        print(error)

        await message.answer(
        "Не смог рассчитать блюдо 😢\n\n"
        "Попробуй написать подробнее, например:\n"
        "2 яйца, овсянка 80 г, банан"
        )
        return

    today = date.today().isoformat()

    add_food_entry(
        message.from_user.id,
        today,
        food_name,
        calories,
        proteins,
        fats,
        carbs
    )

    await message.answer(
        f"✅ Записал блюдо:\n\n"
        f"🍽 {food_name}\n"
        f"🔥 Калории: {calories} ккал\n"
        f"🥩 Белки: {proteins} г\n"
        f"🥑 Жиры: {fats} г\n"
        f"🍞 Углеводы: {carbs} г",
        reply_markup=profile_menu
    )

    await state.clear()


# ДНЕВНИК ЗА ДЕНЬ
@router.message(lambda message: message.text == "📊 Дневник за день")
async def daily_food_diary(message: Message):

    user = get_user(message.from_user.id)

    if not user:
        await message.answer(
            "Сначала рассчитай КБЖУ 😊"
        )
        return

    today = date.today().isoformat()

    entries = get_today_food_entries(
        message.from_user.id,
        today
    )

    if not entries:
        await message.answer(
            "Сегодня пока нет записанных блюд 🍽",
            reply_markup=profile_menu
        )
        return

    total_calories = sum(entry[2] for entry in entries)
    total_proteins = sum(entry[3] for entry in entries)
    total_fats = sum(entry[4] for entry in entries)
    total_carbs = sum(entry[5] for entry in entries)

    calories_goal = user[11]
    proteins_goal = user[12]
    fats_goal = user[13]
    carbs_goal = user[14]

    text = "📊 Дневник питания за сегодня\n\n"

    for entry in entries:
        text += (
            f"ID: {entry[0]}\n"
            f"🍽 {entry[1]}\n"
            f"🔥 {entry[2]} ккал | "
            f"🥩 {entry[3]} Б | "
            f"🥑 {entry[4]} Ж | "
            f"🍞 {entry[5]} У\n\n"
        )

    text += (
        f"━━━━━━━━━━━━━━━\n"
        f"ИТОГО ЗА ДЕНЬ:\n\n"
        f"🔥 Калории: {total_calories} / {calories_goal} ккал\n"
        f"🥩 Белки: {total_proteins} / {proteins_goal} г\n"
        f"🥑 Жиры: {total_fats} / {fats_goal} г\n"
        f"🍞 Углеводы: {total_carbs} / {carbs_goal} г\n\n"

        f"ОСТАЛОСЬ:\n"
        f"🔥 {calories_goal - total_calories} ккал\n"
        f"🥩 {proteins_goal - total_proteins} г белка\n"
        f"🥑 {fats_goal - total_fats} г жиров\n"
        f"🍞 {carbs_goal - total_carbs} г углеводов\n\n"

        f"🗑 Чтобы удалить блюдо:\n"
        f"Напиши: Удалить ID\n\n"
        f"Пример: Удалить 3"
    )

    await message.answer(
        text,
        reply_markup=profile_menu
    )


# УДАЛЕНИЕ  БЛЮДА ИЗ ДНЕВНИКА
@router.message(lambda message: message.text.startswith("Удалить "))
async def delete_food(message: Message):

    try:
        entry_id = int(message.text.replace("Удалить ", ""))
    except:
        await message.answer(
            "Напиши так:\n\n"
            "Удалить 3"
        )
        return

    delete_food_entry(
        entry_id,
        message.from_user.id
    )

    await message.answer(
        f"🗑 Блюдо с ID {entry_id} удалено.\n\n"
        f"Нажми «📊 Дневник за день», чтобы проверить.",
        reply_markup=profile_menu
    )


# ВСЕГДА ВОЗВРАЩАТЬСЯ ДОМОЙ
@router.message(StateFilter("*"), F.text == "🏠 Главное меню")
async def back_to_main(message: Message, state: FSMContext):
    await state.clear()

    await message.answer(
        "🏠 Вы вернулись в главное меню",
        reply_markup=main_menu
    )