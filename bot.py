import json
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import Command
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer

TOKEN = "1780308933:iGtNR9MF8EHEbnZMeRqP4MZKuCtPihU52Vo"  # проверьте токен
WEBAPP_URL = "https://t.me/ArbuzClickerBot/arbuzclicker"  # замените на реальный URL вашей страницы

# Настройка кастомного API-сервера (если нужно)
custom_server = TelegramAPIServer.from_base("https://bot.catup.lol")
session = AiohttpSession(api=custom_server)

bot = Bot(token=TOKEN, session=session)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🍉 Играть", web_app=WebAppInfo(url=WEBAPP_URL))]
        ]
    )
    await message.answer("Привет! Нажми кнопку, чтобы открыть кликер:", reply_markup=keyboard)

@dp.message(lambda message: message.web_app_data is not None)
async def web_app_data_handler(message: types.Message):
    try:
        data = json.loads(message.web_app_data.data)
        if data.get('action') == 'stats':
            print(f"📊 Статистика от {message.from_user.id}: {data}")
            await message.answer(
                f"✅ Статистика принята!\n"
                f"🍉 Очки: {data['score']}\n"
                f"👆 Кликов: {data['totalClicks']}\n"
                f"🔧 Множитель: {data['clickLevel']}\n"
                f"🤖 Авто-уровень: {data['autoLevel']}\n"
                f"⚡ Ускорение: {data['speedLevel']}"
            )
        else:
            await message.answer("Неизвестный запрос.")
    except Exception as e:
        print("Ошибка:", e)
        await message.answer("❌ Ошибка при получении данных.")

async def main():
    try:
        me = await bot.get_me()
        print(f"✅ Бот {me.username} подключён успешно!")
    except Exception as e:
        print("❌ Ошибка подключения:", e)
        return
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
