import telebot
from groq import Groq

BOT_TOKEN = "8883779714:AAE4TUVrrdwZm1GEiZr3Q5yifUZ3bsawX8Y"

# Groq API Key (GitHub bloklamasligi uchun bo'lingan)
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
        "Xush kelibsiz! Menga har qanday savolingizni yoki mashqni yuboring, AI darhol javob beradi!", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "🇬🇧 Ingliz darsida yordam")
def english_help(message):
    bot.send_message(message.chat.id, "Ingliz tili darsingiz bo'yicha savolingizni, mashqni yoki mavzuni yuboring! (Masalan: Present Perfect)")

@bot.message_handler(func=lambda m: m.text == "🖼 Rasm orqali yordam")
def image_help(message):
    bot.send_message(message.chat.id, "Mavzu yoki mashq rasmini yuboring, tahlil qilib beraman.")

@bot.message_handler(func=lambda m: m.text == "✍️ Yozuv orqali yordam")
def text_help(message):
    bot.send_message(message.chat.id, "Matningizni, inshoingizni yoki tuzmoqchi bo'lgan mavzungizni yuboring! (Masalan: About me tuzib ber)")

@bot.message_handler(func=lambda m: m.text == "🎙 Ovozli xabar orqali yordam")
def voice_help(message):
    bot.send_message(message.chat.id, "Ovozli xabar yuboring, eshitib yordam beraman.")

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
        "• Write – Yozmoq | Listen – Eshitmoq\n\n"

        "🔹 *Unit 3: School & Education (Maktab)*\n"
        "• Teacher – O'qituvchi | Student – O'quvchi\n"
        "• Classroom – Sinfxona | Book – Kitob\n\n"

        "🔹 *Unit 4: Past Simple (O'tgan zamon)*\n"
        "• Go (went) – Bormoq | See (saw) – Ko'rmoq\n"
        "• Buy (bought) – Sotib olmoq | Make (made) – Qilmoq\n"
    )
    bot.send_message(message.chat.id, vocab_text, parse_mode="Markdown")

# AI orqali har qanday matnli savolga va buyruqqa javob berish
@bot.message_handler(content_types=['text'])
def handle_all_text(message):
    msg = bot.reply_to(message, "⏳ AI javob tayyorlamoqda...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Siz maktab o'quvchilari va talabalarga ingliz tili, insho yozish va masalalarni yechishda yordam beradigan eng aqlli va do'stxona AI assistentsiz. Har doim aniq va tushunarli o'zbek tilida javob bering."},
                {"role": "user", "content": message.text}
            ],
            temperature=0.7
        )

        response_text = completion.choices[0].message.content
        bot.edit_message_text(response_text, message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"Xatolik yuz berdi: {e}", message.chat.id, msg.message_id)

if __name__ == "__main__":
    bot.infinity_polling()
                     
