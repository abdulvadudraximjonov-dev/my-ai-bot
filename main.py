import telebot

TOKEN = "8883779714:AAE4TUVrrdwZm1GEiZr3Q5yifUZ3bsawX8Y"
bot = telebot.TeleBot(TOKEN)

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
        "Xush kelibsiz! Kerakli bo'limni tanlang:", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "🇬🇧 Ingliz darsida yordam")
def english_help(message):
    bot.send_message(message.chat.id, "Ingliz tili darsingiz bo'yicha savolingizni yuboring!")

@bot.message_handler(func=lambda m: m.text == "🖼 Rasm orqali yordam")
def image_help(message):
    bot.send_message(message.chat.id, "Mavzu yoki mashq rasmini yuboring, tahlil qilib beraman.")

@bot.message_handler(func=lambda m: m.text == "✍️ Yozuv orqali yordam")
def text_help(message):
    bot.send_message(message.chat.id, "Matningiz yoki inshongizni yuboring, xatolarini tuzatib beraman.")

@bot.message_handler(func=lambda m: m.text == "🎙 Ovozli xabar orqali yordam")
def voice_help(message):
    bot.send_message(message.chat.id, "Ovozli xabaringizni yuboring, talaffuzingizni eshitib yordam beraman.")

# Destination A1 (1-15 Unit) to'liq lug'at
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

if __name__ == "__main__":
    bot.infinity_polling()
    
