import asyncio
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from aiogram import types
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.filters import Command, CommandObject
from aiogram.types import ChatPermissions

from filters.adminGroupFilter import GroupAdminFilter
from filters.groupsFilter import GroupFilter
from loader import dp


TASHKENT_TZ = ZoneInfo("Asia/Tashkent")


@dp.message(
    GroupFilter(),
    GroupAdminFilter(),
    Command("ro", prefix="!#/", ignore_case=True)
)
async def readOnlyHandler(
    message: types.Message,
    command: CommandObject
):
    # Reply qilingan xabarni tekshirish
    reply = message.reply_to_message

    if not reply:
        await message.reply("Biror xabarga reply qilib komandani yuboring!")
        return

    member = reply.from_user

    if not member:
        await message.reply("Xabar muallifini aniqlab bo‘lmadi!")
        return

    # Bot faqat Supergroup'da restrict qila oladi
    # if message.chat.type != ChatType.SUPERGROUP:
    #     await message.reply("Bu funksiya faqat Supergroup'da ishlaydi!")
    #     return

    # Komanda argumentlarini olish
    args = (command.args or "").split(maxsplit=1)

    try:
        time = int(args[0]) if args else 5

        if time <= 0:
            await message.reply("Vaqt 0 dan katta bo‘lishi kerak!")
            return

    except ValueError:
        await message.reply("Vaqtni daqiqada kiriting! Masalan: /ro 10 Spam")
        return

    description = args[1] if len(args) > 1 else "Mavjud emas"

    # Cheklov tugash vaqtini hisoblash
    until_date = datetime.now(TASHKENT_TZ) + timedelta(minutes=time)

    try:
        await message.chat.restrict(
            user_id=member.id,
            permissions=ChatPermissions(
                can_send_messages=False
            ),
            until_date=until_date
        )

    except TelegramBadRequest as e:
        await message.reply(f"Telegram xatoligi: {e.message}")
        return

    except TelegramForbiddenError:
        await message.reply("Botda foydalanuvchini cheklash uchun ruxsat yo‘q!")
        return

    await message.answer(
        f"{member.mention_html()} foydalanuvchi "
        f"{time} daqiqaga yozish huquqidan mahrum etildi!\n"
        f"Sabab: {description}"
    )

@dp.message(GroupFilter(), GroupAdminFilter(), Command('unro', prefix='!#/'))
async def UnReadOnlyHandler(
    message: types.Message,
):
    reply = message.reply_to_message
    if not reply:
        await message.reply(f"Xabarga reply qilinmadi!")
        return
    member = reply.from_user
    if not member:
        await message.reply(f"Foydalanuvchi olinmadi!")
        return
    await message.chat.restrict(member.id, permissions=ChatPermissions(can_send_messages=True))
    await message.answer(f"{member.mention_html()} foydalanuvchi tiklandi!!")

@dp.message(GroupFilter(), GroupAdminFilter(), Command('ban', prefix='!#/'))
async def banUserHandler(message: types.Message):
    reply = message.reply_to_message
    if not reply:
        await message.reply(f"Xabar reply qilinmadi!")
        return
    member = reply.from_user
    if not member:
        await message.reply(f"Foydalanuvchi olinmadi!")
        return
    await message.chat.ban(user_id=member.id)
    await message.answer(f"{member.mention_html()} foydalanuvchi haydaldi!")
    sourceMessage = await message.answer("Xabar 5 sekond'da o'chadi!")
    await asyncio.sleep(5)
    await sourceMessage.delete()

@dp.message(GroupFilter(), GroupAdminFilter(), Command('unban', prefix='!#/'))
async def unbanUserHandler(message: types.Message):
    reply = message.reply_to_message
    if not reply:
        await message.reply(f"Xabar reply qilinmadi!")
        return
    member = reply.from_user
    if not member:
        await message.reply(f"Foydalanuvchi olinmadi!")
        return
    await message.chat.unban(member.id)
    await message.answer(f"Endi ushbu {member.mention_html()} foydalanuvchi guruhga qo'shilishi mumkin!")