import os
import telebot
import base64
from groq import Groq

BOT_TOKEN = "8883779714:AAE4TUVrrdwZm1GEiZr3Q5yifUZ3bsawX8Y"

GROQ_KEY_PART1 = "gsk_I4yGI3DaGhyhegHXjBg0"
GROQ_KEY_PART2 = "WGdyb3FYY0XUxwZfYxtagdNhMBY380HD"
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", GROQ_KEY_PART1 + GROQ_KEY_PART2)

bot = telebot.TeleBot(BOT_TOKEN)
client = Groq(api_key=GROQ_API_KEY)

# 📘 DESTINATION A1: BARCHA UNITLARNING TO'LIQ LUG'ATI
UNITS_DATA = {
    "Unit 1": (
        "📘 *Destination A1 — Unit 1: Family & Friends*\n\n"
        "• Family – Oila\n• Parent – Ota-ona\n• Mother – Ona\n• Father – Ota\n"
        "• Son – O'g'il farzand\n• Daughter – Qiz farzand\n• Brother – Aka/Uka\n"
        "• Sister – Opa/Singil\n• Friend – Do'st\n• Best friend – Eng yaqin do'st\n"
        "• Baby – Chaqaloq\n• Child – Bola\n• Children – Bolalar\n• Adult – Kattalar\n"
        "• Man – Erkaki\n• Woman – Ayol\n• Live – Yashamoq\n• Love – Sevmoq\n"
        "• Help – Yordam bermoq\n• Visit – Ziyorat qilmoq / Borib ko'rmoq"
    ),
    "Unit 2": (
        "📘 *Destination A1 — Unit 2: Actions & Daily Routine*\n\n"
        "• Play – O'ynamoq\n• Read – O'qimoq\n• Write – Yozmoq\n• Listen – Eshitmoq\n"
        "• Watch – Ko'rmoq / Tomosha qilmoq\n• Speak – Gapirmoq\n• Study – Ta'lim olmoq\n"
        "• Walk – Piyoda yurmoq\n• Run – Yugurmoq\n• Cook – Ovqat tayyorlamoq\n"
        "• Eat – Yemoq\n• Drink – Ichmoq\n• Sleep – Uxlamoq\n• Wake up – Uyg'onmoq\n"
        "• Wash – Yuvmoq\n• Clean – Tozalamoq\n• Work – Ishlamoq\n• Rest – Dam olmoq"
    ),
    "Unit 3": (
        "📘 *Destination A1 — Unit 3: School & Learning*\n\n"
        "• School – Maktab\n• Teacher – O'qituvchi\n• Student – O'quvchi\n• Classroom – Sinfxona\n"
        "• Lesson – Dars\n• Subject – Fan\n• Book – Kitob\n• Notebook – Daftar\n"
        "• Pen – Ruchka\n• Pencil – Qalam\n• Eraser – O'chirg'ich\n• Desk – Parta\n"
        "• Board – Doska\n• Homework – Uy vazifasi\n• Test – Sinov/Test\n• Exam – Imtihon\n"
        "• Learn – O'rganmoq\n• Ask – So'ramoq\n• Answer – Javob bermoq"
    ),
    "Unit 4": (
        "📘 *Destination A1 — Unit 4: Past Events & Irregular Verbs*\n\n"
        "• Go (went) – Bormoq\n• See (saw) – Ko'rmoq\n• Buy (bought) – Sotib olmoq\n"
        "• Come (came) – Kelmoq\n• Take (took) – Olmoq\n• Make (made) – Bajarmoq/Yasamoq\n"
        "• Give (gave) – Bermoq\n• Get (got) – Olmoq/Ega bo'lmoq\n• Have (had) – Ega bo'lmoq\n"
        "• Meet (met) – Uchrashmoq\n• Think (thought) – O'ylamoq\n• Know (knew) – Bilmoq\n"
        "• Say (said) – Aytmoq\n• Tell (told) – So'zlab bermoq"
    ),
    "Unit 5": (
        "📘 *Destination A1 — Unit 5: Food & Drink*\n\n"
        "• Food – Ovqat/Oziq-ovqat\n• Drink – Ichimlik\n• Apple – Olma\n• Banana – Banan\n"
        "• Water – Suv\n• Bread – Non\n• Milk – Süt\n• Tea – Choy\n• Coffee – Kofe\n"
        "• Cheese – Pishloq\n• Meat – Go'sht\n• Rice – Guruch\n• Sugar – Shakar\n"
        "• Breakfast – Nonushta\n• Lunch – Tushlik\n• Dinner – Kechki ovqat\n"
        "• Delicious – Mazali\n• Hungry – Och qolgan\n• Thirsty – Chanqagan"
    )
}

def main_keyboard():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🇬🇧 Ingliz darsida yordam")
    markup.row("🖼 Rasm orqali yordam", "✍️ Yozuv orqali yordam")
    markup.row("🎙 Ovozli xabar orqali yordam")
    markup.row("📚 Destination A1 (Bo'limlar)")
    return markup

def vocab_menu():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("📌 Unit 1", "📌 Unit 2", "📌 Unit 3")
    markup.row("📌 Unit 4", "📌 Unit 5")
    markup.row("⬅️ Bosh menyuga qaytish")
    return markup

@bot.message_handler(commands=['start'])
def start_cmd(message):
    bot.send_message(
        message.chat.id, 
        "Xush kelibsiz! Menga matn, savol yoki rasm yuboring, AI javob beradi!", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "📚 Destination A1 (Bo'limlar)")
def open_vocab_menu(message):
    bot.send_message(message.chat.id, "Kerakli unitni tanlang:", reply_markup=vocab_menu())

@bot.message_handler(func=lambda m: m.text == "⬅️ Bosh menyuga qaytish")
def back_to_main(message):
    bot.send_message(message.chat.id, "Bosh menyudasiz.", reply_markup=main_keyboard())

# UNITNIG SHAXSIY LUG'ATINI YUBORISH
@bot.message_handler(func=lambda m: m.text.replace("📌 ", "") in UNITS_DATA)
def send_unit_vocab(message):
    unit_key = message.text.replace("📌 ", "")
    bot.send_message(message.chat.id, UNITS_DATA[unit_key], parse_mode="Markdown")

# RASMLARNI TAHLIL QILISH
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    msg = bot.reply_to(message, "⏳ Rasm tahlil qilinmoqda...")
    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        base64_image = base64.b64encode(downloaded_file).decode('utf-8')

        caption = message.caption if message.caption else "Rasmdagi barcha matn va mashqlarni o'qib, o'zbek tiliga tarjima qilib va yechib ber."

        completion = client.chat.completions.create(
            model="llama-3.2-11b-vision-preview",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": caption},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }
            ],
            temperature=0.7
        )

        response_text = completion.choices[0].message.content
        bot.edit_message_text(response_text, message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"Xatolik yuz berdi: {e}", message.chat.id, msg.message_id)

# MATNLI SAVOLLAR
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    msg = bot.reply_to(message, "⏳ AI o'ylanmoqda...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Siz aqlli va yordamchi AI assistentsiz. O'zbek tilida aniq javob bering."},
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
        
