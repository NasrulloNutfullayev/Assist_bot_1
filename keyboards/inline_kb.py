from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CopyTextButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.Database import Database

db = Database()

add_table_reply = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="➕Jadval qo'shish", callback_data="add_table")]
])

bosh_menu_admin = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="➕Jadval qo'shish", callback_data="add_table")], 
    [InlineKeyboardButton(text="👀Mening Jadvallarim", callback_data="my_tables")]
])

bosh_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="➕Jadval qo'shish", callback_data="add_table")], 
    [InlineKeyboardButton(text="👀Mening Jadvallarim", callback_data="my_tables")]
])

bekor_qilish = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text = "❌Bekor qilish", callback_data="cancel")]
])

tamommi = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text = "✅HA", callback_data="yes_add"), InlineKeyboardButton(text = "📋 Tugatish", callback_data="no_add")],
    [InlineKeyboardButton(text = "❌Bekor qilish", callback_data="cancel")]
])


async def paginate(page: int, user_id):
    if page<0:
        return False
    else:
        # [[1,2,3,....,10], [11,12,13,....,20], [21,22,..]...]
        # [(id,nomi,narxi), (id,nomi,narxi), ....]
        data = db.get_all(user_id)
        if not data:
            return False
        list_ = []
        for i in range(0, len(data), 10):
            list_.append(data[i:10+i])
        keyboard = InlineKeyboardBuilder()
        try:
            for i in list_[page]:
                keyboard.add(InlineKeyboardButton(text=f"{i[2]}", callback_data=f"table:{i[0]}"))
            keyboard.adjust(2).as_markup()
        except:
            return False
        # keyboard.add(InlineKeyboardButton(text="◀️", callback_data=f"page:{page-1}"), InlineKeyboardButton(text="▶️", callback_data=f"page:{page+1}"))
        pasti = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="◀️", callback_data=f"page:{page-1}"),InlineKeyboardButton(text="❌", callback_data="cancel"), InlineKeyboardButton(text="▶️", callback_data=f"page:{page+1}")]])
        for row in   pasti.inline_keyboard:
            keyboard.row(*row)
        return keyboard.as_markup()
    
async def table_reply(table_id, link):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📥 Yuklab olish", callback_data=f"download:{table_id}")],
        [InlineKeyboardButton(text="🔖 Linkni nusxalash", copy_text=CopyTextButton(text=f"{link}"))],
        [InlineKeyboardButton(text="🗑️ Jadvalni o'chirish", callback_data=f"delete:{table_id}")],
        [InlineKeyboardButton(text="👀Mening Jadvallarim", callback_data="my_tables")]
    ])  

async def delete_table(table_id):
    return InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="❎ Bekor qilish", callback_data="cancel")],
    [InlineKeyboardButton(text="🗑️ O'chirish", callback_data=f"delete:sure:{table_id}")]
])


reply_ans = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel")],
    [InlineKeyboardButton(text="✅ Qatnashish", callback_data="ishtirok_etish")]
])


answer_sure = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel")],
    [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data="sure_answers")]
])