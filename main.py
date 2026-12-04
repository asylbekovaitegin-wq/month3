from aiogram import Dispatcher, Router, Bot, F
import asyncio
import logging
from aiogram.fsm.storage.memory import MemoryStorage

from src.handlers import router_main

token_my = "9018345585:AAHBMTskfTNXi6T-XSp0Uy7tCHjKOeFrR2E"


async def main():
    bot = Bot(token=token_my)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(router=router_main)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())