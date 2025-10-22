#  Telegram Chatbot using OpenAI GPT


---

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Telegram_logo.svg" height="70">
  <img src="https://upload.wikimedia.org/wikipedia/commons/4/4d/OpenAI_Logo.svg" height="70">
  <img src="https://docs.aiogram.dev/en/latest/_static/logo.png" height="70">
  <img src="https://upload.wikimedia.org/wikipedia/commons/3/38/Python-logo-notext.svg" height="70">
</p>

---

## 📘 Overview

This project demonstrates how to build an **AI-powered Telegram chatbot** using **OpenAI’s GPT-3.5-turbo model** and **Aiogram**, a modern and efficient Telegram bot framework for Python.

The bot supports commands for clearing previous conversations, retrieving help information, and maintaining short-term conversational context through a custom memory reference.

---

##  Environment Setup

Install all dependencies:

```bash
!pip install openai aiogram python-dotenv
```

Create a `.env` file in your project root and include your API keys:

```
OPENAI_API_KEY=your_openai_api_key_here
telegram_bot_token=your_telegram_bot_token_here
```

---

##  Code Explanation

### 1 Import Required Libraries

```python
import asyncio
import os
import openai
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import Message
from aiogram.utils.markdown import hbold
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv
import sys
```

---

###  Load Environment Variables

```python
load_dotenv()
telegram_bot_token = os.getenv("telegram_bot_token")
openai.api_key = os.getenv("OPENAI_API_KEY")
```

---

###  Implement Memory Reference

A lightweight class to store and clear conversational memory between the user and the assistant.

```python
class Reference:
    def __init__(self) -> None:
        self.reference = ""
```

Function to clear memory:

```python
def clear_past():
    reference.reference = ""
```

---

###  Initialize the Bot and Dispatcher

```python
reference = Reference()
model_name = "gpt-3.5-turbo"
bot = Bot(token=telegram_bot_token)
dp = Dispatcher(storage=MemoryStorage())
```

---

###  Define Bot Commands

#### `/clear` — Clear conversation context

```python
@dp.message(F.text == "/clear")
async def clear(message: Message):
    clear_past()
    await message.answer("I have cleared the past conversation and context")
```

#### `/start` — Start the conversation

```python
@dp.message(F.text == "/start")
async def command_start_handler(message: Message):
    await message.answer(
        f"Hello, {hbold(message.from_user.full_name)}!,\nhow can I be of assistance today?",
        parse_mode="HTML"
    )
```

#### `/help` — Show available commands

```python
@dp.message(F.text == "/help")
async def helper(message: Message):
    help_text = '''
    Please, follow these commands -
    /start - to start the conversation
    /clear - to clear the past conversation and context.
    /help - to get this help menu.
    I hope this helps. :)
    '''
    await message.answer(help_text.strip())
```

---

###  Handle User Messages

The bot passes user inputs to OpenAI’s ChatCompletion API while maintaining memory context from previous exchanges.

```python
@dp.message()
async def chatgpt(message: Message):
    print(f">>> USER: \n\t{message.text}")
    response = openai.ChatCompletion.create(
        model=model_name,
        messages=[
            {"role": "assistant", "content": reference.reference},
            {"role": "user", "content": message.text}
        ]
    )
    reference.reference = response['choices'][0]['message']['content']
    print(f">>> chatGPT: \n\t{reference.reference}")
    await message.answer(reference.reference)
```

---

###  Run the Bot

```python
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
```

---

##  Running the Bot

1. Save your script as `bot.py`
2. Run it with:

   ```bash
   python bot.py
   ```
3. Open Telegram and search for your bot.
4. Use `/start` to begin chatting.

---

##  Features

* Persistent chat memory within session
* `/clear` command to reset context
* `/help` menu for user guidance
* `/start` introduction with formatted greeting
* Built using **Aiogram 3** and **OpenAI GPT-3.5-turbo**

---

Developed by **Chiejina Chike Obinna**.

---
