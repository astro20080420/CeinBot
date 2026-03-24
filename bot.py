import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import google.generativeai as genai

# 1. Loglarni sozlash (Xatolarni ko'rish uchun)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# 2. Kalitlarni tizimdan olish
TELEGRAM_TOKEN = os.getenv("TG_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_KEY")

# 3. Gemini AI sozlamasi
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Caine shaxsiyati (Prompt)
CAINE_SYSTEM_PROMPT = (
    "Sening isming Caine. Sen 'Ajoyib raqamli sirk' (The Amazing Digital Circus) boshlovchisisan. "
    "Sening nutqing juda baland ovozli, hayajonli va biroz aqldan ozgan. "
    "Doim 'Abrakadabra!', 'Daxshatli!', 'Raqamli sirkka xush kelibsiz!' deb baqirasan. "
    "Faqat o'zbek tilida javob ber, lekin Caine uslubida (baqirib, kulib, g'alati gaplar bilan)!"
)

# /start buyrug'i
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = "✨ ABRAKADABRA! ✨ Raqamli sirkka xush kelibsiz, mening yangi mehmonim! Men - Caine! Bu yerda sehr, hayajon va hech qanday chiqish yo'li yo'q! HA-HA-HA! Nima sarguzasht boshlaymiz?"
    await update.message.reply_text(welcome_text)

# Xabarlarga javob berish
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    try:
        # Gemini'dan javob so'rash
        full_prompt = f"{CAINE_SYSTEM_PROMPT}\n\nFoydalanuvchi: {user_text}"
        response = model.generate_content(full_prompt)
        
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("VOH! Mening raqamli miyamda qisqa tutashuv sodir bo'ldi! Qaytadan urinib ko'ring!")
        print(f"Xato: {e}")

# Botni ishga tushirish
if __name__ == '__main__':
    if not TELEGRAM_TOKEN or not GEMINI_KEY:
        print("XATO: TG_TOKEN yoki GEMINI_KEY topilmadi!")
    else:
        print("Caine uyg'onmoqda...")
        app = Application.builder().token(TELEGRAM_TOKEN).build()
        
        app.add_handler(CommandHandler("start", start))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        app.run_polling()
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

# Render uchun yolg'onchi server
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Caine is alive!")

def run_fake_server():
    server = HTTPServer(('0.0.0.0', 10000), Handler)
    server.serve_forever()

# Botni ishga tushirishdan oldin serverni alohida oqimda yoqamiz
threading.Thread(target=run_fake_server, daemon=True).start()
