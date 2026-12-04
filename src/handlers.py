from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup

router_main = Router()

class Quiz(StatesGroup):
    waiting_quiz = State()

from src.keyboards import replay_btn, inline_btn


@router_main.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("hello", reply_markup=replay_btn)


@router_main.message(Command("about"))
async def abot_handler(message: Message):
    await message.answer(
        "Привет меня зовут kukurma, я твой персональный тг-бот, в последующем у меня будут свои функции)"
    )


@router_main.message(F.text.lower() == "пока")
async def parting(message: Message):
    await message.answer("До скорых встреч!!!")


@router_main.message(F.text == "Python")
async def parting(message: Message):
    await message.answer(
        "Python 🐍 — простой и универсальный язык программирования. Используется для backend-разработки, создания Telegram-ботов, автоматизации, анализа данных и искусственного интеллекта."
    )


@router_main.message(F.text == "Java")
async def parting(message: Message):
    await message.answer(
        "Java ☕️ — объектно-ориентированный язык программирования. Используется для разработки Android-приложений, серверных систем и крупных корпоративных проектов."
    )


@router_main.message(F.text == "JavaScript")
async def parting(message: Message):
    await message.answer(
        "JavaScript 🌐 — язык программирования, который позволяет создавать интерактивные веб-сайты и приложения. Используется как во frontend, так и в backend-разработке."
    )


@router_main.message(Command("docs"))
async def cmd_docs(message: Message):
    await message.answer(
        "Выбери язык, чтобы перейти к официальной документации:",
        reply_markup=inline_btn,
    )



