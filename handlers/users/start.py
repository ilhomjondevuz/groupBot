from aiogram import types
from aiogram.filters import CommandStart

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), CommandStart())
async def bot_start(message: types.Message):
    await message.answer(f"Salom, {message.from_user.full_name}!")