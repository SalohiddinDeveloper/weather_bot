from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton

from loader import db


def generate_cities_menu(telegram_id):
    builder = ReplyKeyboardBuilder()

    cities = db.get_cities(telegram_id)

    for city in cities:
        builder.button(text=city.get("name"))

    builder.adjust(2)

    builder.row(
        KeyboardButton(text="🗑️ Shaharlar ro'yxatini tozalash")
    )

    return builder.as_markup(resize_keyboard=True)
