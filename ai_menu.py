from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# ПИТАНИЕ ПО КБЖУ
def generate_menu(goal, calories, proteins, fats, carbs, allowed_foods, forbidden_foods):

    prompt = f"""
Ты профессиональный фитнес-нутрициолог.

Составь меню на 1 день СТРОГО под эти показатели:

Цель: {goal}

КБЖУ на день:
Калории: {calories} ккал
Белки: {proteins} г
Жиры: {fats} г
Углеводы: {carbs} г

Разрешённые продукты:
{allowed_foods}

Запрещённые продукты:
{forbidden_foods}

ВАЖНЫЕ ПРАВИЛА:
1. Меню должно максимально попадать в указанное КБЖУ.
2. Отклонение по калориям не больше 5%.
3. Отклонение по белкам, жирам и углеводам не больше 10%.
4. Не используй запрещённые продукты.
5. Если разрешённые продукты указаны не "любые", используй только их.
6. Укажи граммовки каждого продукта.
7. Раздели меню на: завтрак, обед, перекус, ужин.
8. В конце напиши итоговое КБЖУ всего меню.

Оформи красиво с emoji.
Пиши на русском языке.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# ПОСЧЕТ КБЖУ В ДНЕВНИК
import json


def analyze_food(food_text):

    prompt = f"""
Ты фитнес-нутрициолог.

Определи примерное КБЖУ блюда по описанию пользователя.

Описание:
{food_text}

Верни ответ СТРОГО в JSON формате:

{{
  "food_name": "название блюда",
  "calories": 0,
  "proteins": 0,
  "fats": 0,
  "carbs": 0
}}

Только JSON. Без текста до и после.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response.choices[0].message.content

    print("AI RESULT:", result)

    return json.loads(result)