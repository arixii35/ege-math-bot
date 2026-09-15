from pathlib import Path

from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    FSInputFile
)
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from answers import ANSWERS
from database import add_correct, add_wrong

router = Router()


#Путь к папке tests
BASE_DIR = Path(__file__).resolve().parent.parent
TESTS_DIR = BASE_DIR / "tests"

#Состояние ожидания ответа
class TestState(StatesGroup):
    waiting_answer = State()

@router.callback_query(F.data == "tests")
async def tests_menu(callback: CallbackQuery):

    buttons = []
    for number in range(1, 20):
        buttons.append(
            [
                InlineKeyboardButton(
                    text=f"Задание {number}",
                    callback_data=f"task_{number}"
                )
            ]
        )
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=buttons
    )
    await callback.message.answer(
        "📝 Выберите номер задания:",
        reply_markup=keyboard
    )
    await callback.answer()

@router.callback_query(F.data.startswith("task_"))
async def choose_type(callback: CallbackQuery):
    task_number = callback.data.split("_")[1]
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Вариант 1",
                    callback_data=f"{task_number}_type_1"
                ),
                InlineKeyboardButton(
                    text="Вариант 2",
                    callback_data=f"{task_number}_type_2"
                )
            ]
        ]
    )
    await callback.message.answer(
        f"📝 Задание №{task_number}\n\n"
        "Выберите вариант:",
        reply_markup=keyboard
    )
    await callback.answer()

@router.callback_query(F.data.contains("_type_"))
async def send_task(callback: CallbackQuery, state: FSMContext):
    task_number, _, task_type = callback.data.partition("_type_")
    image_path = (
        TESTS_DIR
        / f"task{task_number}"
        / f"type{task_type}.png"
    )

    if not image_path.exists():
        await callback.message.answer(
            "❌ Изображение задания не найдено."
        )
        await callback.answer()
        return

    photo = FSInputFile(image_path)

    await callback.message.answer_photo(
        photo=photo,
        caption=(
            f"📝 Задание №{task_number}\n"
            f"Вариант {task_type}\n\n"
            "Введите ответ:"
        )
    )

    await state.set_state(TestState.waiting_answer)
    await state.update_data(
        task=task_number,
        task_type=task_type
    )
    await callback.answer()

@router.message(TestState.waiting_answer)
async def check_answer(message: Message, state: FSMContext):

    if not message.text:
        await message.answer(
            "✏️ Введите ответ текстом."
        )
        return

    data = await state.get_data()
    task = data["task"]
    task_type = data["task_type"]
    user_answer = message.text.strip()

    # Нормализация ответа
    user_answer = user_answer.replace(",", ".")
    user_answer = user_answer.replace(" ", "")

    correct_answer = ANSWERS[(task, task_type)]["answer"]

    correct_normalized = correct_answer.strip()
    correct_normalized = correct_normalized.replace(",", ".")
    correct_normalized = correct_normalized.replace(" ", "")

    #ЗАДАНИЯ 1–12
    if int(task) <= 12:

        if user_answer == correct_normalized:
            add_correct(message.from_user.id)
            await message.answer(
                "✅ Правильно!\n\n"
                f"Ответ: {correct_answer}"
            )
        else:

            add_wrong(message.from_user.id)

            await message.answer(
                "❌ Неправильно.\n\n"
                f"Правильный ответ: {correct_answer}"
            )

    #ЗАДАНИЯ 13–19
    else:
        solution = ANSWERS[(task, task_type)]["solution"]
        await message.answer(
            f"📚 Правильный ответ:\n"
            f"{correct_answer}\n\n"
            f"💡 Решение:\n"
            f"{solution}"
        )
    await state.clear()