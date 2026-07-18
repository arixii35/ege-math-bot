import asyncio

from answers import ANSWERS
from database import add_correct, add_wrong, get_progress

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

TOKEN = "8888042733:AAHBTJIro7A2b8bGLeiYuUNVDBQEqKZIa58"
bot = Bot(token=TOKEN)
dp = Dispatcher()

class TestState(StatesGroup):
    waiting_answer = State()

#СТАРТ
@dp.message(CommandStart())
async def start(message: Message):

    name = message.from_user.first_name

    #КНОПКИ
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
    #ТЕКСТ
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

#РАЗДЕЛ ТЕОРИИ
@dp.callback_query(F.data == "theory")
async def theory(callback: CallbackQuery):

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
#ВЕКТОРЫ
pphoto11 = FSInputFile("теория/вект.png")
@dp.callback_query(F.data == "vectors")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=pphoto11,
                                        caption="↗ Векторы"
                                        )
#СТЕПЕНИ И КОРНИ
photo11 = FSInputFile("теория/степент.png")
@dp.callback_query(F.data == "powers")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo11,
                                        caption="📚 Степени и корни"
                                        )
#НЕРАВЕНСТВА
photo10 = FSInputFile("теория/неравенстват.png")
@dp.callback_query(F.data == "inequalities")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo10,
                                        caption="📙 Неравенства"
                                        )
#ФУНКЦИИ И ГРАФИКИ
photo9 = FSInputFile("теория/графикит.png")
@dp.callback_query(F.data == "functions")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo9,
                                        caption="📕 Функции и графики"
                                        )
#ГЕОМЕТРИЯ
photo8 = FSInputFile("теория/геомтрият.png")
@dp.callback_query(F.data == "geometry")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo8,
                                        caption="📐 Геометрия"
                                        )
#СТЕРЕОМЕТРИЯ
photo7 = FSInputFile("теория/стереометрият.png")
@dp.callback_query(F.data == "stereometry")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo7,
                                        caption="📏 Стереометрия"
                                        )
#ВЕРОЯТНОСТЬ
photo6 = FSInputFile("теория/вероятност.png")
@dp.callback_query(F.data == "probability")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo6,
                                        caption="📊 Вероятность"
                                        )
#ЭКОНОМИЧЕСКИЕ ЗАДАЧИ
photo5 = FSInputFile("теория/экономт.png")
@dp.callback_query(F.data == "economics")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo5,
                                        caption="📈 Экономические задачи"
                                        )
#ТЕОРИЯ ЧИСЕЛ
photo4 = FSInputFile("теория/числат.png")
@dp.callback_query(F.data == "number_theory")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo4,
                                        caption="🔥 Теория чисел"
                                        )
#ТРИГОНОМЕТРИЯ
photo3 = FSInputFile("теория/тргонометрият.png")
@dp.callback_query(F.data == "trigonometry")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo3,
                                        caption="📓 Тригонометрия"
                                        )

    await callback.answer()
#ПРОИЗВОДНАЯ
photo = FSInputFile("теория/произт.png")
@dp.callback_query(F.data == "derivative")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo,
                                        caption="📒 Производная"
                                        )

    await callback.answer()
#ПАРАМЕТРЫ
photo1 = FSInputFile("теория/парамет.png")
@dp.callback_query(F.data == "parameters")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo1,
                                        caption="💎 Параметры"
                                        )

    await callback.answer()
# ЛОГАРИФМЫ
photo2 = FSInputFile("теория/логарт.png")
@dp.callback_query(F.data == "logarithms")
async def logarithms(callback: CallbackQuery):
    await callback.message.answer_photo(photo=photo2,
                                        caption="📔 Логарифмы"
                                        )

    await callback.answer()


#ШПАРГАЛКИ
@dp.callback_query(F.data == "cheats")
async def cheats(callback: CallbackQuery):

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
#ШПОРА ВЕКТОРОВ
photo24 = FSInputFile("шпоры/шпора3.png")
@dp.callback_query(F.data == "cheat_vectors")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo24,
                                        caption="↗ Векторы"
                                        )
#ШПОРА НЕРАВЕНСТВ
photo23 = FSInputFile("шпоры/шпора1.png")
@dp.callback_query(F.data == "cheat_inequalities")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo23,
                                        caption="📙 Неравенства"
                                        )
#ШПОРА ФУНКЦИЙ
photo22 = FSInputFile("шпоры/шпора2.png")
@dp.callback_query(F.data == "cheat_functions")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo22,
                                        caption="📕 Функции"
                                        )
#ШПОРА ПРОИЗВОДНОЙ
photo21 = FSInputFile("шпоры/шпора4.png")
@dp.callback_query(F.data == "cheat_derivative")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo21,
                                        caption="📒 Производная"
                                        )
#ШПОРА ТРИГОНОМЕТРИИ
photo20 = FSInputFile("шпоры/шпора5.png")
@dp.callback_query(F.data == "cheat_trig")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo20,
                                        caption="📓 Тригонометрия"
                                        )
#ШПОРА ЛОГАРИФМОВ
photo19 = FSInputFile("шпоры/шпора6.png")
@dp.callback_query(F.data == "cheat_log")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo19,
                                        caption="📔 Логарифмы"
                                        )
#ШПОРА СТЕПЕНЕЙ И КОРНЕЙ
photo18 = FSInputFile("шпоры/шпора7.png")
@dp.callback_query(F.data == "cheat_powers")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo18,
                                        caption="📚 Степени и корни"
                                        )
#ШПОРА ГЕОМЕТРИИ
photo17 = FSInputFile("шпоры/шпора8.png")
@dp.callback_query(F.data == "cheat_geometry")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo17,
                                        caption="📐 Геометрия"
                                        )
#ШПОРА СТЕРЕОМЕТРИИ
photo16 = FSInputFile("шпоры/шпора9.png")
@dp.callback_query(F.data == "cheat_stereo")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo16,
                                        caption="📏 Стереометрия"
                                        )
#ШПОРА ВЕРОЯТНОСТИ
photo15 = FSInputFile("шпоры/шпора10.png")
@dp.callback_query(F.data == "cheat_probability")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo15,
                                        caption="📊 Вероятность"
                                        )
#ШПОРА ЭКОНОМИКИ
photo14 = FSInputFile("шпоры/шпора11.png")
@dp.callback_query(F.data == "cheat_economics")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo14,
                                        caption="📈 Экономика"
                                        )
#ШПОРА ПАРАМЕТРОВ
photo13 = FSInputFile("шпоры/шпора12.png")
@dp.callback_query(F.data == "cheat_parameters")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo13,
                                        caption="💎 Параметры"
                                        )
#ШПОРА ТЕОРИЯ ЧИСЕЛ
photo12 = FSInputFile("шпоры/шпора13.png")
@dp.callback_query(F.data == "cheat_numbers")
async def derivative(callback: CallbackQuery):

    await callback.message.answer_photo(photo=photo12,
                                        caption="🔥 Теория чисел"
                                        )


#КНОПКА ТЕСТЫ
@dp.callback_query(F.data == "tests")
async def tests(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[]
    )
    for i in range(1, 20):

        keyboard.inline_keyboard.append(

            [
                InlineKeyboardButton(
                    text=f"Задание {i}",
                    callback_data=f"task_{i}"
                )
            ]

        )
    await callback.message.answer(
        "📝 Выбери номер задания:",
        reply_markup=keyboard
    )
    await callback.answer()

#ВЫБОР ТИПА
@dp.callback_query(F.data.startswith("task_"))
async def choose_type(callback: CallbackQuery):

    number = callback.data.split("_")[1]

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="Тип 1",
                    callback_data=f"{number}_type_1"
                ),

                InlineKeyboardButton(
                    text="Тип 2",
                    callback_data=f"{number}_type_2"
                )
            ]
        ]
    )

    await callback.message.answer(
        f"📝 Задание №{number}\n\nВыбери вариант:",
        reply_markup=keyboard
    )
    await callback.answer()

#ОТПРАВКА ЗАДАНИЯ
@dp.callback_query(F.data.contains("_type_"))
async def send_task(callback: CallbackQuery, state: FSMContext):

    data = callback.data.split("_")
    number = data[0]
    type_number = data[2]
    photo = FSInputFile(
        f"tests/task{number}/type{type_number}.png"
    )

    await state.update_data(
        task=number,
        task_type=type_number
    )

    await state.set_state(TestState.waiting_answer)
    await callback.message.answer_photo(
        photo=photo,
        caption=(
            f"📝 Задание №{number}\n\n"
            "✍️ Реши задание и отправь только ответ.\n"
            "(для 2 части самопроверка, напиши любое число)"
        )
    )

    await callback.answer()

#ОТВЕТ
@dp.message(TestState.waiting_answer)
async def check_answer(message: Message, state: FSMContext):

    data = await state.get_data()
    task = data["task"]
    task_type = data["task_type"]
    info = ANSWERS[(task, task_type)]

    correct_answer = (
        info["answer"]
        .strip()
        .replace(",", ".")
        .replace(" ", "")
    )

    user_answer = (
        message.text
        .strip()
        .replace(",", ".")
        .replace(" ", "")
    )

#ВТОРАЯ ЧАСТЬ (13-19)
    if int(task) >= 13:

        await message.answer(
            f"📖 Самопроверка\n\n"
            f"✅ Правильный ответ: {correct_answer}\n\n"
            f"📝 Краткое решение:\n\n"
            f"{info['solution']}"
        )
        await state.clear()
        return

#ПЕРВАЯ ЧАСТЬ (1-12)
    user_id = message.from_user.id
    if user_answer == correct_answer:

        add_correct(user_id)
        await message.answer(
            "✅ Правильно!\n\n"
            "Отличная работа!"
        )
    else:

        add_wrong(user_id)
        await message.answer(
            f"❌ Неверно.\n\n"
            f"Правильный ответ: {correct_answer}"
        )
    await state.clear()

#КНОПКА ПРОГРЕСС
@dp.callback_query(F.data == "progress")
async def progress(callback: CallbackQuery):

    data = get_progress(callback.from_user.id)
    if data is None:
        await callback.message.answer(
            "📊 Пока нет статистики.\n\n"
            "Решите хотя бы одно задание!"
        )

        await callback.answer()
        return

    correct, wrong = data
    total = correct + wrong
    percent = round(correct / total * 100)

    await callback.message.answer(
        f"📊 Ваш прогресс\n\n"
        f"✅ Правильных ответов: {correct}\n"
        f"❌ Неправильных ответов: {wrong}\n"
        f"📚 Всего решено: {total}\n"
        f"📈 Успешность: {percent}%"
    )
    await callback.answer()

#ЗАПУСК БОТА
async def main():
    print("Бот запущен ✅")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())