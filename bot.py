# bot.py
# Skeleton file for AI Daily Planner Bot

from aiogram import Bot, Dispatcher, executor, types
import os

# Загружаем токен из переменной окружения (для безопасности)
API_TOKEN = os.getenv("BOT_TOKEN")

# Проверка: если токен не найден
if not API_TOKEN:
    print("❌ BOT_TOKEN is missing. Please set it in environment variables.")
    exit()

# Создаём бота и диспетчер
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Базовая команда /start
@dp.message_handler(commands=['start'])
async def start_command(message: types.Message):
    await message.reply("👋 Привет! Я Daily Planner Bot. Помогу тебе управлять задачами!")

# Запуск
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
