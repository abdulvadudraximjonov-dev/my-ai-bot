import telebot
import base64
from groq import Groq

# Token va API kalitlar
BOT_TOKEN = "8883779714:AAE4TUVrrdwZm1GEiZr3Q5yifUZ3bsawX8Y"
GROQ_API_KEY = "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"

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
        "Xush kelibsiz! Menga matn, masala yoki mashq rasmini yuboring, yechimini beraman!", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "🇬🇧 Ingliz darsida yordam")
def english_help(message):
    bot.send_message(message.chat.id, "Ingliz tili darsingiz bo'yicha savolingizni yoki mashqni yuboring!")

@bot.message_handler(func=lambda m: m.text == "🖼 Rasm orqali yordam")
def image_help(message):
    bot.send_message(message.chat.id, "Masala yoki mashq rasmini yuboring, yechib tushuntirib beraman.")

@bot.message_handler(func=lambda m: m.text == "✍️ Yozuv orqali yordam")
def text_help(message):
    bot.send_message(message.chat.id, "Matningizni yoki savolingizni yuboring, xatolarini tuzatib yordam beraman.")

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
        "• Write – Yozmoq | Listen – Eshitmoq\n"
        "• Watch – Tomosha qilmoq | Study – O'rganmoq\n\n"

        "🔹 *Unit 3: School & Education (Maktab)*\n"
        "• Teacher – O'qituvchi | Student – O'quvchi\n"
        "• Classroom – Sinfxona | Book – Kitob\n"
        "• Pen – Ruchka | Subject – Fan\n\n"

        "🔹 *Unit 4: Past Simple (O'tgan zamon)*\n"
        "• Go (went) – Bormoq | See (saw) – Ko'rmoq\n"
        "• Buy (bought) – Sotib olmoq | Make (made) – Qilmoq\n\n"

        "🔹 *Unit 5: Food & Drink (Yemak-ichmak)*\n"
        "• Apple – Olma | Bread – Non | Water – Suv\n"
        "• Milk – Sut | Breakfast – Nonushta\n"
        "• Lunch – Tushlik | Dinner – Kechki ovqat\n\n"

        "🔹 *Unit 6: Past Continuous*\n"
        "• Sleep – Uxlamoq | Walk – Piyoda yurmoq\n"
        "• Talk – Gaplashmoq | Cook – Ovqat pishirmoq\n\n"

        "🔹 *Unit 7: Jobs & Work (Kasblar)*\n"
        "• Doctor – Shifokor | Driver – Haydovchi\n"
        "• Farmer – Dehqon | Police officer – Militsioner\n"
        "• Teacher – O'qituvchi | Worker – Ishchi\n\n"

        "🔹 *Unit 8: Present Perfect*\n"
        "• Already – Allaqachon | Just – Hozirgina\n"
        "• Never – Hech qachon | Ever – Qachondir\n\n"

        "🔹 *Unit 9: Places & Buildings (Joylar)*\n"
        "• City – Shahar | Town – Shaharcha\n"
        "• Hospital – Kasalxona | Park – Bog'\n"
        "• Shop – Do'kon | Street – Ko'cha\n\n"

        "🔹 *Unit 10: Adjectives (Sifatlar)*\n"
        "• Big – Katta | Small – Kichik\n"
        "• Happy – Xursand | Sad – Xafa\n"
        "• Fast – Tez | Slow – Sekin\n\n"

        "🔹 *Unit 11: Transport (Transport)*\n"
        "• Bus – Avtobus | Car – Mashina\n"
        "• Train – Poezd | Plane – Samolyot\n"
        "• Bicycle – Velosiped | Fly – Uchmoq\n\n"

        "🔹 *Unit 12: Weather & Nature (Tabiat va Havo)*\n"
        "• Sun – Quyosh | Rain – Yag'ir\n"
        "• Snow – Qor | Wind – Shamol\n"
        "• Hot – Issiq | Cold – Sovuq\n\n"

        "🔹 *Unit 13: Hobbies & Free Time (Qiziqishlar)*\n"
        "• Music – Musiqa | Sport – Sport\n"
        "• Game – O'yin | Dance – Raqs tushmoq\n"
        "• Swim – Cho'milmoq | Sing – Kuylamoq\n\n"

        "🔹 *Unit 14: Clothes (Kiyimlar)*\n"
        "• Shirt – Ko'ylak | Trousers – Shim\n"
        "• Shoes – Oyoq kiyim | Hat – Shapka\n"
        "• Jacket – Kurtka | Wear – Kiymoq\n\n"

        "🔹 *Unit 15: Revision & Summary (Takrorlash)*\n"
        "• Review – Takrorlash | Vocabulary – Lug'at\n"
        "• Grammar – Grammatika | Exercise – Mashq\n"
        "• Answer – Javob | Question – Savol\n"
    )
    bot.send_message(message.chat.id, vocab_text, parse_mode="Markdown")

# Rasm yuborilganda (AI rasmni tahlil qiladi va masalani yechadi)
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    msg = bot.reply_to(message, "⏳ Rasmdagi masala tahlil qilinmoqda...")
    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        base64_image = base64.b64encode(downloaded_file).decode('utf-8')

        caption = message.caption if message.caption else "Rasmdagi masala yoki mashqni to'liq yechib, o'zbek tilida tushuntirib ber."

        completion = client.chat.completions.create(
            model="llama-3.2-11b-vision-preview",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": caption},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            temperature=0.7
        )

        response_text = completion.choices[0].message.content
        bot.edit_message_text(response_text, message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"Xatolik yuz berdi: {e}", message.chat.id, msg.message_id)

# Matnli savollarga AI orqali javob berish
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    msg = bot.reply_to(message, "⏳ O'ylanmoqda...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Siz aqlli va yordamchi AI assistentsiz. Savollarga va topshiriqlarga tushunarli o'zbek tilida javob bering."},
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
                              
