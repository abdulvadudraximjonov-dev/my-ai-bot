import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
import requests

# API kalitlaringiz:
BOT_TOKEN = "8003779714:AAE4TUVrDkZn1GElZr3QSyifUZ3bsawX0Y"
GROQ_API_KEY = (
    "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"
)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def ask_groq(prompt: str) -> str:
  url = "https://api.groq.com/openai/v1/chat/completions"
  headers = {
      "Authorization": f"Bearer {GROQ_API_KEY}",
      "Content-Type": "application/json",
  }
  payload = {
      "model": "llama-3.3-70b-versatile",
      "messages": [{"role": "user", "content": prompt}],
  }

  try:
    response = requests.post(url, json=payload, headers=headers, timeout=30)
    data = response.json()
    if response.status_code == 200:
      return data["choices"][0]["message"]["content"]
    else:
      error_msg = data.get("error", {}).get("message", "Noma'lum xatolik")
      return f"❌ API Xatosi: {error_msg}"
  except Exception as e:
    return f"❌ Ulanishda xatolik: {e}"


@dp.message(CommandStart())
async def start_cmd(message: types.Message):
  await message.answer(
      f"Salom {message.from_user.first_name}! 👋\n\nMen AI yordamchingizman."
      " Savolingizni yuboring!"
  )


@dp.message(F.text)
async def ai_text_reply(message: types.Message):
  await bot.send_chat_action(chat_id=message.chat.id, action="typing")
  loop = asyncio.get_event_loop()
  reply_text = await loop.run_in_executor(None, ask_groq, message.text)
  await message.answer(reply_text)


@dp.message(F.photo)
async def photo_reply(message: types.Message):
  await message.answer(
      "📷 Hozircha faqat matnli savollarga javob bera olaman. Iltimos,"
      " savolingizni matn ko'rinishida yozing!"
  )


async def main():
  print("AI Bot 24/7 rejimda ishga tushdi...")
  await dp.start_polling(bot)


if __name__ == "__main__":
  asyncio.run(main())
  
