import io

from aiogram import types
from aiogram.filters import Command

from filters.adminGroupFilter import GroupAdminFilter
from filters.groupsFilter import GroupFilter
from loader import dp, bot


@dp.message(GroupFilter(), GroupAdminFilter(), Command('set_photo', prefix="#/"))
async def setPhoto(message: types.Message):
    sourceMessage = message.reply_to_message

    if not sourceMessage or not sourceMessage.photo:
        await message.answer("Rasmga reply qilib /set_photo yoki #set_photo yuboring!")
        return

    photo = sourceMessage.photo[-1]

    buffer = io.BytesIO()

    await bot.download(photo, destination=buffer)

    inputFile = types.BufferedInputFile(
        buffer.getvalue(),
        filename="group_photo.jpg"
    )

    await message.chat.set_photo(photo=inputFile)

    await message.answer("Guruh rasmi yangilandi!")