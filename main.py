from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio

from handlers.start import router
from database import create_db

TOKEN = "8895538103:AAEuI1-I9jHSa8yECg_r3EUZ5Ygwa9Clt7s"

bot = Bot(token=TOKEN)

dp = Dispatcher(storage=MemoryStorage())

dp.include_router(router)


async def main():

    create_db()

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())