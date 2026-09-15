from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
router = Router()


@router.message(CommandStart())
async def start(message: Message):

    name = message.from_user.first_name
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📚 Теория",
                    callback_data="theory"
                ),
                InlineKeyboardButton(
                    text="📌 Шпаргалки",
                    callback_data="cheats"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📝 Тесты",
                    callback_data="tests"
                ),
                InlineKeyboardButton(
                    text="📊 Прогресс",
                    callback_data="progress"
                )
            ]
        ]
    )

    text = (
        f"Привет, {name}! 👋\n\n"
        "Я бот для подготовки к ЕГЭ "
        "по профильной математике.\n\n"

        "Здесь ты найдешь:\n"
        "📚 Теорию\n"
        "📌 Шпаргалки\n"
        "📝 Тесты\n"
        "📊 Статистику прогресса\n\n"

        "Выбери нужный раздел 👇"
    )
    await message.answer(
        text,
        reply_markup=keyboard
    )