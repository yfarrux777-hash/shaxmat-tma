import asyncio
import logging
import os
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# Logging sozlamasi
logging.basicConfig(level=logging.INFO)

# Render Environment Variables dan olinadi
BOT_TOKEN = os.getenv("BOT_TOKEN", "BU_YERGA_BOT_TOKENINGIZNI_QOYING")
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://yfarrux777-hash.github.io/shaxmat-tma/")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Render "Web Service" port tekshiruvidan o'tishi uchun yengil server
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

    def log_message(self, format, *args):
        pass


def run_health_server():
    port = int(os.getenv("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_name = message.from_user.first_name or "Do'st"

    text = (
        f"Salom, <b>{user_name}</b>! ♟\n\n"
        f"<b>Shaxmat Mini App</b> ga xush kelibsiz!\n"
        f"Bu yerda AI bot bilan o‘ynashingiz, do‘stlaringizni taklif qilishingiz va "
        f"statistikalaringizni kuzatib borishingiz mumkin.\n\n"
        f"O‘yinni boshlash uchun quyidagi tugmani bosing 👇"
    )

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="♟ O‘yinni boshlash",
                    web_app=WebAppInfo(url=WEB_APP_URL)
                )
            ]
        ]
    )

    await message.answer(text, reply_markup=keyboard, parse_mode="HTML")


async def main():
    # Render uchun portni fonda ishga tushiramiz
    Thread(target=run_health_server, daemon=True).start()
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())