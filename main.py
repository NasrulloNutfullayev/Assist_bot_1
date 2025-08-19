import asyncio
import logging
from aiogram import Bot, Dispatcher
from data.config import TOKEN
from handlers import routers
from middlewares.message_middleware import MessageLoggerMiddleware
from middlewares.callback_middleware import CallbackLoggerMiddleware
from utils.notify_admins import on_startup_notify
from utils.set_bot_cmmands import set_bot_commands

bot = Bot(token = str(TOKEN))
dp = Dispatcher()

dp.message.middleware(MessageLoggerMiddleware())
dp.callback_query.middleware(CallbackLoggerMiddleware())

async def main():
    for router in routers:
        dp.include_router(router)
    await set_bot_commands(bot)
    await on_startup_notify(bot)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
