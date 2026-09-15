import asyncio

from aiogram import Bot, Dispatcher
from config import TOKEN

from handlers.start import router as start_router
from handlers.theory import router as theory_router
from handlers.cheats import router as cheats_router
from handlers.tests import router as tests_router
from handlers.progress import router as progress_router

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(start_router)
dp.include_router(theory_router)
dp.include_router(cheats_router)
dp.include_router(tests_router)
dp.include_router(progress_router)


async def main():
    print("Бот запущен ✅")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())