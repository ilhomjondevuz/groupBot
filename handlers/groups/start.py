from aiogram.filters import CommandStart
from aiogram.types import Message

from filters.groups_message import GroupMessageFilter
from loader import dp


@dp.message(GroupMessageFilter(), CommandStart())
async def startGroup(message: Message):
    await message.reply(f"Salom {message.from_user.full_name}, siz guruhdasiz!")