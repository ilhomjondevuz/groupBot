from aiogram import types

from loader import bot


async def set_default_commands():
    commands = [
            types.BotCommand(command="start", description="Botni ishga tushurish/Srated bot"),
            types.BotCommand(command="help", description="Yordam/Help"),
            types.BotCommand(command="set_photo", description="Guruh rasmini o'zgartirish/Update group photo"),
            types.BotCommand(command="set_title", description="Guruh sarlavhasini o'zgartirish/Update group title"),
            types.BotCommand(command="set_description", description="Guruh mantini o'zgartirish/Update group description"),
        ]
    await bot.set_my_commands(
        commands, types.BotCommandScopeDefault()
    )
