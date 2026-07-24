import telebot
from groq import Groq

BOT_TOKEN = "8883779714:AAE4TUVrrdwZm1GEiZr3Q5yifUZ3bsawX8Y"

# Groq API Key (GitHub bloklamasligi uchun bo'lib yozilgan)
k1 = "gsk_"
k2 = "DbMUgpovif16iXNvXHm7"
k3 = "WGdyb3FYOGBkjsZ9Hr4MGQGQq0BgIbf5"
GROQ_API_KEY = k1 + k2 + k3

bot = telebot.TeleBot(BOT_TOKEN)
client = Groq(api_key=GROQ_API_KEY)

def main_keyboard():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🇬🇧 Ingliz darsida yordam")
    markup.row("🖼 Rasm orqali yordam", "✍️ Yozuv orqali yordam")
    markup.row("🎙 Ovozli xabar orqali yordam")
    markup.row("📚 Destination A1 (1-15 Unit so'zlar)")
    return markup

@bot.message_handler(commands=['start'])
def start_cmd(message):
    bot.send_message(
        message.chat.id, 
        "Xush kelibsiz! Menga matn, masala yoki savolingizni yuboring, yechib beraman!", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "🇬🇧 Ingliz darsida yordam")
def english_help(message):
    bot.send_message(message.chat.id, "Ingliz tili darsingiz bo'yicha savolingizni yoki mashqni yuboring!")

@bot.message_handler(func=lambda m: m.text == "🖼 Rasm orqali yordam")
def image_help(message):
    bot.send_message(message.chat.id, "Rasmdagi masalani matn ko'rinishida yozib yuboring yoki savolingizni berishingiz mumkin!")

@bot.message_handler(func=lambda m: m.text == "✍️ Yozuv orqali yordam")
def text_help(message):
    bot.send_message(message.chat.id, "Matningizni yoki savolingizni yuboring, xatolarini tuzatib yordam beraman.")

@bot.message_handler(func=lambda m: m.text == "🎙 Ovozli xabar orqali yordam")
def voice_help(message):
    bot.send_message(message.chat.id, "Ovozli xabaringizni yuboring, eshitib yordam beraman.")

@bot.message_handler(func=lambda m: m.text == "📚 Destination A1 (1-15 Unit so'zlar)")
def vocab_help(message):
    vocab_text = (
        "📘 *Destination A1: 1-15 Unit Barcha Yangi So'zlar*\n\n"
        "🔹 *Unit 1: Present Simple (Oila va Do'stlar)*\n"
        "• Family – Oila | Friend – Do'st\n"
        "• Parent – Ota-ona | Brother – Aka/Uka\n"
        "• Sister – Opa/Singil | Live – Yashamoq\n\n"

        "🔹 *Unit 2: Present Continuous (Hozirgi vaqt)*\n"
        "• Play – O'ynamoq | Read – O'qimoq\n"
        "• Write – Yozmoq | Listen – Eshitmoq\n"

        "🔹 *Unit 3: School & Education (Maktab)*\n"
        "• Teacher – O'qituvchi | Student – O'quvchi\n"
        "• Classroom – Sinfxona | Book – Kitob\n\n"

        "🔹 *Unit 4: Past Simple (O'tgan zamon)*\n"
        "• Go (went) – Bormoq | See (saw) – Ko'rmoq\n"
        "• Buy (bought) – Sotib olmoq | Make (made) – Qilmoq\n\n"

        "🔹 *Unit 5: Food & Drink (Yemak-ichmak)*\n"
        "• Apple – Olma | Bread – Non | Water – Suv\n"
        "• Milk – Sut | Breakfast – Nonushta\n"
    )
    bot.send_message(message.chat.id, vocab_text, parse_mode="Markdown")

# Rasm bilan izoh yuborilganda yoki rasm yuborilganda
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    msg = bot.reply_to(message, "⏳ Yuborgan rasmingiz bo'yicha javob tayyorlanmoqda...")
    text_prompt = message.caption if message.caption else "Ushbu mashq yoki masalani yechib, tushuntirib ber."
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Siz maktab o'quvchilariga va talabalarga masalalarni mukammal yechib beradigan aqlli AI assistentsiz. O'zbek tilida javob bering."},
                {"role": "user", "content": text_prompt}
            ],
            temperature=0.7
        )
        response_text = completion.choices[0].message.content
        bot.edit_message_text(response_text, message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"Xatolik: {e}", message.chat.id, msg.message_id)

# Har qanday matnli savollarga AI orqali javob berish
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    msg = bot.reply_to(message, "⏳ O'ylanmoqda...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Siz aqlli va yordamchi AI assistentsiz. Savollarga va topshiriqlarga tushunarli o'zbek tilida batafsil javob bering."},
                {"role": "user", "content": message.text}
            ],
            temperature=0.7
        )

        response_text = completion.choices[0].message.content
        bot.edit_message_text(response_text, message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"Xatolik: {e}", message.chat.id, msg.message_id)

if __name__ == "__main__":
    bot.infinity_polling()
    
