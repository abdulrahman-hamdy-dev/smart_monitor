from kivy.uix.camera import Camera
from telegram_handler import send_photo_to_telegram
import time

def take_and_send_photo():
    # تشغيل الكاميرا
    cam = Camera(play=True, resolution=(640, 480))
    time.sleep(2) # ثانية عشان الإضاءة
    
    photo_name = "captured_frame.jpg"
    cam.export_to_png(photo_name)
    
    # الربط هنا: بننادي على فص التيليجرام
    send_photo_to_telegram(photo_name)

