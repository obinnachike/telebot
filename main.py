import asyncio
import os
import openai
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import Message
from aiogram.utils.markdown import hbold
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv
import sys

load_dotenv()
telegram_bot_token = os.getenv("telegram_bot_token")
openai.api_key = os.getenv("OPENAI_API_KEY")

#for memory
class Reference:
    '''
    A class to store previous response from the openAI API
    '''

    def __init__(self) -> None:
        self.reference = ""

def clear_past():
    '''
    A function to clear the previous conversation and context
    '''
    reference.reference = ""

reference = Reference()
model_name = "gpt-3.5-turbo"

bot = Bot(token=telegram_bot_token)
dp = Dispatcher(storage=MemoryStorage())


@dp.message(F.text == "/clear")
async def clear(message: Message):
    clear_past()
    reference.reference = ""
    await message.answer(
        "I have cleared the past conversation and context"
    )

@dp.message(F.text == "/start")
async def command_start_handler(message: Message):
    await message.answer(
        f"Hello, {hbold(message.from_user.full_name)}!,\nhow can I be of assistance today?",
        parse_mode="HTML"
    )

@dp.message(F.text == "/help")
async def helper(message: Message):
    help_text = '''
    Please, follow these commands -
    /start - to start the conversation
    /clear - to clear the past conversation and context.
    /help - to get this help menu.
    I hope this helps. :)
    '''
    await message.answer(
        help_text.strip()
    )

@dp.message()
async def chatgpt(message: Message):
    print(f">>> USER: \n\t{message.text}")
    response = openai.ChatCompletion.create(
        model= model_name,
        messages=[
            {"role": "assistant", "content": reference.reference},
            {"role": "user", "content": message.text}
        ]
    )
    reference.reference = response['choices'][0]['message']['content']
    print(f">>> chatGPT: \n\t{reference.reference}")
    await message.answer(reference.reference)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())