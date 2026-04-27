import requests

def send_photo_to_telegram(photo_path):
    # بياناتك الحقيقية
    bot_token = "8465356373:AAH8qYI3VQ9FalFcRM_1jjyNTYJENKGi51M" 
    chat_id = "7537590002" 
    
    url = f"https://api.telegram.org/bot{bot_token}/sendPhoto"
    
    try:
        with open(photo_path, 'rb') as photo:
            files = {'photo': photo}
            data = {'chat_id': chat_id}
            response = requests.post(url, files=files, data=data)
            if response.status_code == 200:
                print("✅ تم الإرسال بنجاح لـ @abdo_monitor_bot")
            else:
                print(f"❌ فشل: {response.text}")
    except Exception as e:
        print(f"⚠️ خطأ برمجى: {e}")

