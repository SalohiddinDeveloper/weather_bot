from aiogram import F
from aiogram import types

from router import router
from loader import db


@router.message(F.text == "🗑️ Shaharlar ro'yxatini tozalash")
async def clear_user_cities(message: types.Message):
    telegram_id = message.from_user.id
    user = db.get_user(telegram_id=telegram_id)
    user_id = user.get("id")

    db.clear_user_cities(user_id)

    await message.answer(text="Shaharlar ro'yxati tozalandi", 
                        reply_markup=types.ReplyKeyboardRemove())
