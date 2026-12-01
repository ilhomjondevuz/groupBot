from aiogram import types

from filters.privateFilter import PrivateFilter
from loader import dp


@dp.message(PrivateFilter(),lambda message: message.text == 'hello')
async def send_hello(msg: types.Message):
    await msg.answer("Va alaykum salom")