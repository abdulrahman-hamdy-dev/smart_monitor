from telegram_handler import send_photo_to_telegram
import os

if os.path.exists("test.jpg"):
    print("🚀 جاري محاولة إرسال صورة الاختبار...")
    send_photo_to_telegram("test.jpg")
else:
    print("❌ الملف test.jpg مش موجود!")

