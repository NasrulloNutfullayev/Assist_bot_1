import os
import re
import json
from data.config import TOKEN
from aiogram import F, Router, Bot
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from states.Tables import create_table
from keyboards.inline_kb import tamommi, bekor_qilish, paginate, table_reply, answer_sure, delete_table, add_table_reply
from utils.Database import Database
from states.Answers import answering
from aiogram.utils.deep_linking import create_start_link
from utils.create_xls import create_excel

bot = Bot(token = TOKEN)
db = Database()
dp = Router()

@dp.callback_query(F.data == "cancel")
async def cancell(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.delete()
    await callback.message.answer("✅Bekor qilindi")

@dp.callback_query(F.data == "yes_add")
async def yes_add(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Ustun nomini kiriting: ", reply_markup=bekor_qilish)
    await state.set_state(create_table.ustun)

@dp.callback_query(F.data == "no_add")
async def finish_creating(callback: CallbackQuery, state: FSMContext):
    nomi = (await state.get_data())["nomi"]
    ustun = (await state.get_data())["ustun"]
    savol = (await state.get_data())["savol"]
    await callback.message.edit_text("Biroz kuting, jadval yaratilmoqda ...")
    db.insert_table(callback.message.chat.id, nomi, ustun, savol)
    import time
    time.sleep(3)
    await callback.message.edit_text("✅Jadval tayyor")

@dp.callback_query(F.data == "add_table")
async def Jadval_add_inline(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_text("Jadval nomini kiriting: ", reply_markup=bekor_qilish)
    await state.set_state(create_table.Nomi)

@dp.message(create_table.Nomi)
async def set_nomi(message: Message, state: FSMContext):
    await state.update_data(nomi = message.text)
    await state.update_data(ustun = [])
    await state.update_data(savol = [])
    await message.answer("Ustun nomini kiriting: ", reply_markup=bekor_qilish)
    await state.set_state(create_table.ustun)

@dp.message(create_table.ustun)
async def set_ustun(message: Message, state: FSMContext):
    ustun = (await state.get_data())["ustun"]
    ustun.append(message.text)
    print(ustun)
    await state.update_data(ustun = ustun)
    await message.answer("Shu ustun so'rovini kiriting: ", reply_markup=bekor_qilish)
    await state.set_state(create_table.savol)

@dp.message(create_table.savol)
async def set_question(message: Message, state: FSMContext):
    savol = (await state.get_data())["savol"]
    savol.append(message.text)
    print(savol)
    await state.update_data(savol = savol)
    await message.answer("Yana qo'shasizmi?", reply_markup = tamommi)

@dp.message(Command("yangi_jadval"))
async def Jadval_add_cmd(message: Message, state: FSMContext):
    await message.reply("Jadval nomini kiriting: ", reply_markup=bekor_qilish)
    await state.set_state(create_table.Nomi)

@dp.callback_query(F.data == "my_tables")
async def view_my_tables_inline(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    reply_m = await paginate(0, callback.message.chat.id)
    if reply_m:
        await callback.message.edit_text("Sizning jadvallaringiz:", reply_markup=reply_m)
    else:
        await callback.message.edit_text("Sizda hozircha jadval mavjud emas", reply_markup=add_table_reply)

@dp.message(Command("mening_jadvallarim"))
async def view_my_tables_cmd(message: Message, state: FSMContext):
    reply_m = await paginate(0, message.chat.id)
    if reply_m:
        await message.reply("Sizning jadvallaringiz:", reply_markup=reply_m)
    else:
        await message.reply("Sizda hozircha jadval mavjud emas", reply_markup=add_table_reply)
    
@dp.callback_query(F.data.startswith("table:"))
async def table_son(callback: CallbackQuery, state: FSMContext):
    table_id = (callback.data.split(":"))[1]
    table = db.get_table(table_id)[0]
    await callback.answer()
    link = await create_start_link(bot = bot, payload = f"{table[1]}|{table_id}", encode=True)
    reply_m = await table_reply(table_id, link)
    await callback.message.edit_text(f"Jadval nomi: {table[2]}\nYaratilgan sanasi: <code>{table[-1]}</code>", parse_mode="HTML", reply_markup=reply_m)

@dp.callback_query(F.data.startswith("page:"))
async def table_page_son(callback: CallbackQuery, state: FSMContext):
    page = int(callback.data.split(":")[1])
    reply_m = await paginate(page, callback.message.chat.id)
    if reply_m:
        await callback.message.edit_reply_markup(reply_markup=reply_m)
    else:
        await callback.answer("Boshqa topilmadi")

@dp.callback_query(F.data.startswith("delete:"))
async def delete_table_(callback: CallbackQuery):
    table_id = callback.data.split(":")[-1]
    if not "sure" in callback.data:
        table = db.get_table(table_id)[0]
        table_name = table[2]
        repl = await delete_table(table_id)
        await callback.message.edit_text(f"Haqiqatdan ham {table_name} nomli jadvalni o'chirib tashlamoqchimisiz?", reply_markup= repl)
    else:
        db.delete_table(table_id)
        await callback.message.edit_text("Jadval o'chirildi ✅")


#________________________________________________Javob berish qismi__________________________________________#




@dp.callback_query(F.data == "ishtirok_etish")
async def ishtirok_etish(callback: CallbackQuery, state: FSMContext):
    await state.update_data(javoblar = [])
    await state.update_data(savol_raqami = 1)
    table_id = (await state.get_data())["table_id"]
    table = db.get_table(table_id)[0]
    savollar = json.loads(table[4])
    savol_soni = len(savollar)
    await state.update_data(savol_soni = savol_soni)
    await state.update_data(savollar = savollar)
    await callback.message.edit_text(text = savollar[0], reply_markup=bekor_qilish)
    if savol_soni == 1:
        await state.update_data(tugadimi = True)
    else:
        await state.update_data(tugadimi = False)
    await state.set_state(answering.savol)

@dp.message(answering.savol)
async def savolga_javob(message: Message, state: FSMContext):
    data = await state.get_data()
    javoblar = list(data["javoblar"])
    javob = message.text
    javoblar.append(javob)
    await state.update_data(javoblar = javoblar)
    tugadimi = data["tugadimi"]
    if tugadimi:
        await message.answer("Javoblaringizni tasdiqlaysizmi?", reply_markup=answer_sure)
    else:
        savollar = data["savollar"]
        savol_soni = data["savol_soni"]
        savol_raqami = data["savol_raqami"]
        await message.answer(text = savollar[savol_raqami], reply_markup=bekor_qilish)
        if savol_soni == savol_raqami+1:
            await state.update_data(tugadimi = True)
        else:
            await state.update_data(savol_raqami = savol_raqami+1)

@dp.callback_query(F.data == "sure_answers")
async def sureee(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    db.write_answers(callback.message.chat.id, data["table_id"], data["javoblar"])
    await callback.message.edit_text("📝 Javobingiz qabul qilindi. So'rovnomada qatnashganingiz uchun rahmat !")
    await state.clear()


#________________________YUKLAB_OLISH______________________________#

import time
@dp.callback_query(F.data.startswith("download:"))
async def download_table(callback: CallbackQuery):

    await callback.message.edit_text("Biroz kuting, jadval tayyorlanmoqda\n▯▯▯▯▯▯▯▯▯▯ 0%")

    table_id = callback.data.split(":")[1]
    table = (db.get_table(table_id))[0]
    table_name = table[2]
    ustun_nomlari = json.loads(table[3])
    table_created_at = table[5]

    await callback.message.edit_text("Biroz kuting, jadval tayyorlanmoqda\n▮▮▯▯▯▯▯▯▯▯ 20%")

    answers = db.get_answerr(table_id)

    if not answers:
        return await callback.message.edit_text("Hozircha hech kim javob bermagan 🫤")

    answers_list = []
    for answer in answers:
        answers_list.append(json.loads(answer[3]))
    await callback.message.edit_text("Biroz kuting, jadval tayyorlanmoqda\n▮▮▮▮▯▯▯▯▯▯ 40%")

    os.makedirs("excels", exist_ok=True)
    safe_name = re.sub(r'[\\/:*?"<>|]', "_", table_name) 
    file_path = os.path.join("excels", f"{safe_name}.xlsx")

    await callback.message.edit_text("Biroz kuting, jadval tayyorlanmoqda\n▮▮▮▮▮▮▮▮▯▯ 80%")
    
    create_excel(ustun_nomlari, answers_list, file_path)
    
    await callback.message.edit_text("Biroz kuting, jadval tayyorlanmoqda\n▮▮▮▮▮▮▮▮▮▮ 100%")
    time.sleep(1)
    await callback.message.delete()    

    file_to_send = FSInputFile(file_path)
    await callback.message.answer_document(file_to_send, caption=f"Ism: <b>{table_name}</b>\nYaratilgan vaqti:<code>{table_created_at}</code>", parse_mode="HTML")

    try:
        os.remove(file_path)
    except:
        pass