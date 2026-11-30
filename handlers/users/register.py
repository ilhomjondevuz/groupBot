from aiogram import types

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(),lambda message: message.text == 'hello')
async def send_hello(msg: types.Message):
    await msg.answer("Va alaykum salom")