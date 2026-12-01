from aiogram import types

from loader import bot


async def set_default_commands():
    commands = [
        types.BotCommand(
            command="start",
            description="Botni ishga tushirish / Запустить бота"
        ),
        types.BotCommand(
            command="help",
            description="Yordam olish / Помощь"
        ),
        types.BotCommand(
            command="ro",
            description="Foydalanuvchini cheklash / Ограничить пользователя"
        ),
        types.BotCommand(
            command="unro",
            description="Cheklovni olib tashlash / Снять ограничение"
        ),
        types.BotCommand(
            command="ban",
            description="Guruhdan chiqarish / Заблокировать пользователя"
        ),
        types.BotCommand(
            command="unban",
            description="Ban'dan chiqarish / Разблокировать пользователя"
        ),
        types.BotCommand(
            command="update_photo",
            description="Guruh rasmini o‘zgartirish / Изменить фото группы"
        ),
        types.BotCommand(
            command="update_title",
            description="Guruh nomini o‘zgartirish / Изменить название группы"
        ),
        types.BotCommand(
            command="set_description",
            description="Guruh tavsifini o‘zgartirish / Изменить описание группы"
        ),
    ]

    await bot.set_my_commands(
        commands=commands,
        scope=types.BotCommandScopeDefault()
    )