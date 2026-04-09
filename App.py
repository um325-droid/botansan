import telebot
from yt_dlp import YoutubeDL
import os

# التوكن حقج
API_TOKEN = '8640172373:AAFxQWMTGxzKFZ0OkxhiXXbc0ZjEV0oy1Pk'
bot = telebot.TeleBot(API_TOKEN)

def download_video(url):
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.mp4',
        'nocheckcertificate': True,
        'quiet': True,
        'addheader': 'User-Agent:Mozilla/5.0'
    }
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'video.mp4'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "هلا أم سلطان! 🚀 بوت إنسان جاهز للتحميل من المقر الجديد.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    url = message.text
    if "http" in url:
        msg = bot.reply_to(message, "ثواني وبيرسل لك الفيديو... ⏳")
        try:
            video_file = download_video(url)
            if os.path.exists(video_file):
                with open(video_file, 'rb') as video:
                    bot.send_video(message.chat.id, video)
                os.remove(video_file)
                bot.delete_message(message.chat.id, msg.message_id)
        except Exception as e:
            bot.reply_to(message, "عذراً، فيه ضغط على السيرفر، جربي رابط ثاني.")
    else:
        bot.reply_to(message, "أرسلي رابط صحيح يا تيمورة.")

bot.infinity_polling()
