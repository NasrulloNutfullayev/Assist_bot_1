from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram import Router
from utils.Database import Database
from data.config import ADMINS
from keyboards.inline_kb import *
from aiogram.fsm.context import FSMContext
from aiogram.utils.deep_linking import decode_payload
from states.Answers import answering


db = Database()
dp = Router()

@dp.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    if " " in message.text:  # Check if there's a payload
        payload = message.text.split(" ", 1)[1]
        decoded_payload = decode_payload(payload)
        table_id = decoded_payload.split("|")[1]
        await state.set_state(answering.payload)
        await state.update_data(payload = decoded_payload)
        await state.update_data(table_id = table_id)

        table = db.get_table(table_id)[0]

        await message.answer(f"Jadval nomi: {table[2]}\nYaratilgan sanasi: <code>{table[-1]}</code>", parse_mode="HTML", reply_markup=reply_ans)



    else:
        if not db.bormi(message.chat.id):
            db.add_user(message.chat.id)
        if message.chat.id in ADMINS:
            return await message.answer("Assalomu alaykum, ADMIN", reply_markup=bosh_menu_admin)
        await message.answer("Assalomu alaykum, Ro'yxatchi botga xush kelibsiz!", reply_markup=bosh_menu)
    

