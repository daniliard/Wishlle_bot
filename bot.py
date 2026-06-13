import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, WebAppInfo
from aiogram.filters import CommandStart, Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://wishlle-4isp.vercel.app")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    builder = InlineKeyboardBuilder()
    builder.button(
        text="🎁 Відкрити Wishlle",
        web_app=WebAppInfo(url=WEBAPP_URL)
    )
    await message.answer(
        "Привіт! 👋\n\nWishlle — твій персональний вішліст.\n\n"
        "Створюй списки побажань, ділись з друзями та ніколи не забувай про важливі дати 🎂",
        reply_markup=builder.as_markup()
    )


@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "📋 Команди:\n"
        "/start — запустити бота\n"
        "/app — відкрити Wishlle\n"
        "/help — довідка"
    )


@dp.message(Command("app"))
async def app_cmd(message: Message):
    builder = InlineKeyboardBuilder()
    builder.button(
        text="🎁 Відкрити Wishlle",
        web_app=WebAppInfo(url=WEBAPP_URL)
    )
    await message.answer("Натисни кнопку щоб відкрити Wishlle:", reply_markup=builder.as_markup())


async def main():
    print("Bot started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
