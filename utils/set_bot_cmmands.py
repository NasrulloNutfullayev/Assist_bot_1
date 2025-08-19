from aiogram.types import BotCommand

async def set_bot_commands(bot):
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="help", description="Yordam olish"),
        BotCommand(command="yangi_jadval", description="Yangi jadval qo'shish"), 
        BotCommand(command="mening_jadvallarim", description="Siz yaratgan jadvallar")
    ]
    await bot.set_my_commands(commands)