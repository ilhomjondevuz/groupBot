from aiogram.filters import CommandStart
from aiogram.types import Message

from filters.groupsFilter import GroupFilter
from loader import dp


@dp.message(GroupFilter(), CommandStart())
async def startGroup(message: Message):
    await message.reply(f"Salom {message.from_user.full_name}, siz guruhdasiz!")