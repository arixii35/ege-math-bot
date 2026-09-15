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
CHEATS_DIR = BASE_DIR / "cheats"


@router.callback_query(F.data == "cheats")
async def cheats_menu(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📙 Неравенства",
                    callback_data="cheat_inequalities"
                ),
                InlineKeyboardButton(
                    text="📕 Функции",
                    callback_data="cheat_functions"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📒 Производная",
                    callback_data="cheat_derivative"
                ),
                InlineKeyboardButton(
                    text="📓 Тригонометрия",
                    callback_data="cheat_trig"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📔 Логарифмы",
                    callback_data="cheat_log"
                ),
                InlineKeyboardButton(
                    text="📚 Степени и корни",
                    callback_data="cheat_powers"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📐 Геометрия",
                    callback_data="cheat_geometry"
                ),
                InlineKeyboardButton(
                    text="📏 Стереометрия",
                    callback_data="cheat_stereo"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📊 Вероятность",
                    callback_data="cheat_probability"
                ),
                InlineKeyboardButton(
                    text="📈 Экономика",
                    callback_data="cheat_economics"
                )
            ],
            [
                InlineKeyboardButton(
                    text="💎 Параметры",
                    callback_data="cheat_parameters"
                ),
                InlineKeyboardButton(
                    text="🔥 Теория чисел",
                    callback_data="cheat_numbers"
                )
            ],
            [
                InlineKeyboardButton(
                    text="↗ Векторы",
                    callback_data="cheat_vectors"
                )
            ]
        ]
    )
    await callback.message.answer(
        "📌 Выбери шпаргалку:",
        reply_markup=keyboard
    )
    await callback.answer()

CHEAT_PHOTOS = {
    "cheat_vectors": ("шпора3.png", "↗ Векторы"),
    "cheat_inequalities": ("шпора1.png", "📙 Неравенства"),
    "cheat_functions": ("шпора2.png", "📕 Функции"),
    "cheat_derivative": ("шпора4.png", "📒 Производная"),
    "cheat_trig": ("шпора5.png", "📓 Тригонометрия"),
    "cheat_log": ("шпора6.png", "📔 Логарифмы"),
    "cheat_powers": ("шпора7.png", "📚 Степени и корни"),
    "cheat_geometry": ("шпора8.png", "📐 Геометрия"),
    "cheat_stereo": ("шпора9.png", "📏 Стереометрия"),
    "cheat_probability": ("шпора10.png", "📊 Вероятность"),
    "cheat_economics": ("шпора11.png", "📈 Экономика"),
    "cheat_parameters": ("шпора12.png", "💎 Параметры"),
    "cheat_numbers": ("шпора13.png", "🔥 Теория чисел")
}

async def send_cheat(callback: CallbackQuery):
    filename, caption = CHEAT_PHOTOS[callback.data]
    photo = FSInputFile(CHEATS_DIR / filename)
    await callback.message.answer_photo(
        photo=photo,
        caption=caption
    )
    await callback.answer()

for callback_data in CHEAT_PHOTOS:
    router.callback_query(F.data == callback_data)(send_cheat)