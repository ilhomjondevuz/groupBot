from aiogram import F
from aiogram.types import Message

from filters.groupsFilter import GroupFilter
from loader import dp, bot


@dp.message(GroupFilter() and F.new_chat_member)
async def newMemberJoin(message: Message):
    members = ", ".join([member.mention_html() for member in message.new_chat_members])
    await message.answer(f"Foydalanuvchi guruhga xush kelibsiz! {members}", parse_mode="html")

@dp.message(GroupFilter() and F.left_chat_member)
async def leftChatMemberHandler(message: Message):
    if message.left_chat_member.id == message.from_user.id:
        await message.answer(f"Left {message.from_user.mention_html()} foydalanuvchi guruhni tark etdi!", parse_mode="html")
    elif message.from_user.id == (await bot.get_me()).id:
        return
    else:
        await message.answer(f"{message.left_chat_member.mention_html()} foydalanuvchi guruhdan haydaldi!!")