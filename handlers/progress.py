from aiogram import Router, F
from aiogram.types import CallbackQuery

from database import get_progress


router = Router()


@router.callback_query(F.data == "progress")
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

    if total == 0:
        percent = 0
    else:
        percent = round(correct / total * 100)

    await callback.message.answer(
        f"📊 Ваш прогресс\n\n"
        f"✅ Правильных ответов: {correct}\n"
        f"❌ Неправильных ответов: {wrong}\n"
        f"📚 Всего решено: {total}\n"
        f"📈 Успешность: {percent}%"
    )

    await callback.answer()