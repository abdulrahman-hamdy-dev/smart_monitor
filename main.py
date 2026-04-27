from kivy.app import App
from kivy.clock import Clock
from camera_provider import take_and_send_photo

class MonitorApp(App):
    def build(self):
        # يلقط صورة كل 30 ثانية ويبعتها
        Clock.schedule_interval(self.auto_step, 30)
        return None # يشتغل في الخلفية

    def auto_step(self, dt):
        take_and_send_photo()

if __name__ == "__main__":
    MonitorApp().run()

