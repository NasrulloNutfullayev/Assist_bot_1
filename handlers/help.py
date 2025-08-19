from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

dp = Router()

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Mavjud buyruqlar:\n/start => Botni qayta ishga tushirish\n/help => Mavjud buyruqlar ro'yxati\n/yangi_jadval => Yangi jadval yaratish\n/mening_jadvallarim => Siz yaratgan jadvallar")

