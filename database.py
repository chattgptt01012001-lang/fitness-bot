import sqlite3


def create_db():
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS food_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        food_name TEXT,
        calories INTEGER,
        proteins INTEGER,
        fats INTEGER,
        carbs INTEGER
        )
    """)
    
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            name TEXT,
            goal TEXT,
            gender TEXT,
            age INTEGER,
            height INTEGER,
            weight INTEGER,
            target_weight INTEGER,
            target_months INTEGER,
            workouts INTEGER,
            steps INTEGER,
            calories INTEGER,
            proteins INTEGER,
            fats INTEGER,
            carbs INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_user(data):
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO users (
            user_id,
            name,
            goal,
            gender,
            age,
            height,
            weight,
            target_weight,
            target_months,
            workouts,
            steps,
            calories,
            proteins,
            fats,
            carbs
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["user_id"],
        data["name"],
        data["goal"],
        data["gender"],
        data["age"],
        data["height"],
        data["weight"],
        data["target_weight"],
        data["target_months"],
        data["workouts"],
        data["steps"],
        data["calories"],
        data["proteins"],
        data["fats"],
        data["carbs"]
    ))

    connection.commit()
    connection.close()


def get_user(user_id):
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE user_id = ?",
        (user_id,)
    )

    user = cursor.fetchone()
    connection.close()

    return user

def add_food_entry(user_id, date, food_name, calories, proteins, fats, carbs):
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO food_entries (
            user_id, date, food_name, calories, proteins, fats, carbs
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        date,
        food_name,
        calories,
        proteins,
        fats,
        carbs
    ))

    connection.commit()
    connection.close()


def get_today_food_entries(user_id, date):
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, food_name, calories, proteins, fats, carbs
        FROM food_entries
        WHERE user_id = ? AND date = ?
    """, (
        user_id,
        date
    ))

    entries = cursor.fetchall()
    connection.close()

    return entries


def delete_food_entry(entry_id, user_id):
    connection = sqlite3.connect("fitness_bot.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM food_entries
        WHERE id = ? AND user_id = ?
    """, (
        entry_id,
        user_id
    ))

    connection.commit()
    connection.close()