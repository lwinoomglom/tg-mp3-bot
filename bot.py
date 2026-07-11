import os
import telebot
from yt_dlp import YoutubeDL
from telebot import apihelper

BOT_TOKEN = '8931998442:AAE5ccfbZXjBbUPQSxGUB7HBJvg18Z72J5w' # ⚠️ သင်၏ Bot Token အမှန်ကို ပြောင်းထည့်ပါ
bot = telebot.TeleBot(BOT_TOKEN)

apihelper.CONNECT_TIMEOUT = 90
apihelper.READ_TIMEOUT = 90

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "မင်္ဂလာပါ! YouTube link ပို့ပေးရင် MP3 ပြောင်းပေးပါမယ်။ (Cloud Server မှ)")

@bot.message_handler(func=lambda message: True)
def download_audio(message):
    url = message.text.strip()
    
    if "youtube.com" not in url and "youtu.be" not in url:
        bot.reply_to(message, "ကျေးဇူးပြု၍ မှန်ကန်သော YouTube link ကို ပို့ပေးပါ။")
        return

    status_msg = bot.reply_to(message, "⏳ အသံဖိုင်အဖြစ် ပြောင်းလဲနေပါပြီ... ခေတ္တစောင့်ဆိုင်းပေးပါ။")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '/tmp/%(title)s.%(ext)s', # Server ရဲ့ ယာယီဖိုဒါထဲသိမ်းမည်
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            mp3_filename = os.path.splitext(filename)[0] + ".mp3"

        with open(mp3_filename, 'rb') as audio:
            bot.send_audio(message.chat.id, audio, caption=info.get('title', 'Audio'))
        
        bot.delete_message(message.chat.id, status_msg.message_id)
        if os.path.exists(mp3_filename):
            os.remove(mp3_filename)

    except Exception as e:
        bot.edit_message_text(f"❌ အမှားအယွင်းရှိပါသည်: {str(e)}", message.chat.id, status_msg.message_id)

print("Bot is running on Cloud...")
bot.infinity_polling()
