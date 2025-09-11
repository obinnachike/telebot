import logging
import asyncio
import os

from aiogram import Bot, Dispatcher, types, F
from aiogram.types import Message
from aiogram.utils.markdown import hbold
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
telegram_bot_token = os.getenv("telegram_bot_token")

# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize bot and dispatcher
bot = Bot(token=telegram_bot_token)
dp = Dispatcher(storage=MemoryStorage())

# Start/help command handler
@dp.message(F.text.in_(['/start', '/help']))
async def command_start_handler(message: Message):
    await message.answer(
        f"Hello, {hbold(message.from_user.full_name)}!",
        parse_mode="HTML"
    )

@dp.message()
async def echo_handler(message: Message) -> None:
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Nice try!")    

# Main entry point
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
  