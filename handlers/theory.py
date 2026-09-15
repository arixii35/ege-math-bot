from pathlib import Path

from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    FSInputFile
)
router = Router()

BASE_DIR = Path(__file__).resolve().parent.parent
THEORY_DIR = BASE_DIR / "theory"


@router.callback_query(F.data == "theory")
async def theory_menu(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📙 Неравенства",
                    callback_data="inequalities"
                ),
                InlineKeyboardButton(
                    text="📕 Функции и графики",
                    callback_data="functions"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📒 Производная",
                    callback_data="derivative"
                ),
                InlineKeyboardButton(
                    text="📓 Тригонометрия",
                    callback_data="trigonometry"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📔 Логарифмы",
                    callback_data="logarithms"
                ),
                InlineKeyboardButton(
                    text="📚 Степени и корни",
                    callback_data="powers"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📐 Геометрия",
                    callback_data="geometry"
                ),
                InlineKeyboardButton(
                    text="📏 Стереометрия",
                    callback_data="stereometry"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📊 Вероятность",
                    callback_data="probability"
                ),
                InlineKeyboardButton(
                    text="📈 Экономика",
                    callback_data="economics"
                )
            ],
            [
                InlineKeyboardButton(
                    text="💎 Параметры",
                    callback_data="parameters"
                ),
                InlineKeyboardButton(
                    text="🔥 Теория чисел",
                    callback_data="number_theory"
                )
            ],
            [
                InlineKeyboardButton(
                    text="↗ Векторы",
                    callback_data="vectors"
                )
            ]
        ]
    )
    await callback.message.answer(
        "📚 Выбери тему для изучения:",
        reply_markup=keyboard
    )
    await callback.answer()

THEORY_PHOTOS = {
    "vectors": ("вект.png", "↗ Векторы"),
    "powers": ("степент.png", "📚 Степени и корни"),
    "inequalities": ("неравенстват.png", "📙 Неравенства"),
    "functions": ("графикит.png", "📕 Функции и графики"),
    "geometry": ("геомтрият.png", "📐 Геометрия"),
    "stereometry": ("стереометрият.png", "📏 Стереометрия"),
    "probability": ("вероятност.png", "📊 Вероятность"),
    "economics": ("экономт.png", "📈 Экономические задачи"),
    "number_theory": ("числат.png", "🔥 Теория чисел"),
    "trigonometry": ("тргонометрият.png", "📓 Тригонометрия"),
    "derivative": ("произт.png", "📒 Производная"),
    "parameters": ("парамет.png", "💎 Параметры"),
    "logarithms": ("логарт.png", "📔 Логарифмы")
}

async def send_theory(callback: CallbackQuery):
    filename, caption = THEORY_PHOTOS[callback.data]
    photo = FSInputFile(THEORY_DIR / filename)
    await callback.message.answer_photo(
        photo=photo,
        caption=caption
    )
    await callback.answer()

for callback_data in THEORY_PHOTOS:
    router.callback_query(F.data == callback_data)(send_theory)