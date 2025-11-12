import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Получаем токен бота из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env файле! Пожалуйста, добавьте ваш токен бота в файл .env")

if BOT_TOKEN == "your_bot_token_here" or len(BOT_TOKEN) < 10:
    raise ValueError(
        "BOT_TOKEN не установлен! Пожалуйста, замените 'your_bot_token_here' в файле .env "
        "на реальный токен, полученный от @BotFather в Telegram."
    )

# Инициализируем бота и диспетчер
try:
    bot = Bot(token=BOT_TOKEN)
except Exception as e:
    raise ValueError(
        f"Ошибка при инициализации бота: {e}\n"
        "Проверьте, что BOT_TOKEN в файле .env содержит правильный токен от @BotFather."
    )
dp = Dispatcher()


# Создаем клавиатуру с кнопками
def get_main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")]
        ],
        resize_keyboard=True
    )
    return keyboard


# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Выберите действие:\n\n"
        "Используйте /links для просмотра инлайн-кнопок со ссылками.",
        reply_markup=get_main_keyboard()
    )


# Обработчик команды /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = (
        "📋 Доступные команды:\n\n"
        "/start - Показать меню с кнопками (reply keyboard)\n"
        "/links - Показать инлайн-кнопки со ссылками\n"
        "/help - Показать эту справку\n\n"
        "💡 Разница:\n"
        "• Reply keyboard (из /start) - кнопки внизу экрана\n"
        "• Inline buttons (из /links) - кнопки внутри сообщения"
    )
    await message.answer(help_text)


# Обработчик кнопки "Привет"
@dp.message(lambda message: message.text == "Привет")
async def handle_hello(message: types.Message):
    user_name = message.from_user.first_name or "пользователь"
    await message.answer(f"Привет, {user_name}!")


# Обработчик кнопки "Пока"
@dp.message(lambda message: message.text == "Пока")
async def handle_goodbye(message: types.Message):
    user_name = message.from_user.first_name or "пользователь"
    await message.answer(f"До свидания, {user_name}!")


# Создаем инлайн-клавиатуру с URL-ссылками
def get_links_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📰 Новости", url="https://www.bbc.com/news")],
            [InlineKeyboardButton(text="🎵 Музыка", url="https://music.youtube.com")],
            [InlineKeyboardButton(text="📺 Видео", url="https://www.youtube.com")]
        ]
    )
    return keyboard


# Обработчик команды /links
@dp.message(Command("links"))
async def cmd_links(message: types.Message):
    await message.answer(
        "Выберите категорию:",
        reply_markup=get_links_keyboard()
    )


# Главная функция для запуска бота
async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

