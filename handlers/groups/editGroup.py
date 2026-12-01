import io

from aiogram import types
from aiogram.filters import Command

from filters.adminGroupFilter import GroupAdminFilter
from filters.groupsFilter import GroupFilter
from loader import dp, bot


@dp.message(GroupFilter(), GroupAdminFilter(), Command('update_photo', prefix="#/!"))
async def updatePhoto(message: types.Message):
    sourceMessage = message.reply_to_message

    if not sourceMessage or not sourceMessage.photo:
        await message.answer("Rasmga reply qilib /update_photo yoki #update_photo yuboring!")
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

@dp.message(GroupFilter(), GroupAdminFilter(), Command('update_title', prefix="#/!"))
async def updateTitle(message: types.Message):
    sourceMessage = message.reply_to_message
    if not sourceMessage:
        await message.reply(f"Guruh nomiga reply qiling")
        return
    title = sourceMessage.text
    await bot.set_chat_title(message.chat.id, title)

@dp.message(GroupFilter(), GroupAdminFilter(), Command('set_description', prefix='#/!'))
async def updateDescription(message: types.Message):
    sourceMessage = message.reply_to_message
    if not sourceMessage:
        await message.reply(f"Guruh descruption'ga reply qiling")
        return
    description = sourceMessage.text
    await bot.set_chat_description(message.chat.id, description)