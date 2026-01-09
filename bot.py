import asyncio
from aiogram import Bot, Dispatcher, types, F

# Вставьте ваши данные
API_TOKEN = '8283080959:AAGZqRJszSlOMbEfXE4JaYwyDzmQB7HIk9A'
# Список ID пользователей (теперь это список/кортеж)
MY_IDS = [5170992912, 5481588339]

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

async def send_to_all(message: types.Message):
    """Функция для рассылки медиа всем указанным ID"""
    for user_id in MY_IDS:
        try:
            await message.copy_to(chat_id=user_id)
        except Exception as e:
            print(f"Не удалось отправить пользователю {user_id}: {e}")

@dp.message(F.media_group_id)
async def handle_media_group(message: types.Message):
    """Обработка альбомов"""
    await send_to_all(message)

@dp.message(F.photo | F.video | F.document | F.audio | F.voice | F.video_note)
async def forward_media(message: types.Message):
    """Пересылка одиночных медиафайлов"""
    await send_to_all(message)

async def main():
    print("Бот запущен и работает...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
