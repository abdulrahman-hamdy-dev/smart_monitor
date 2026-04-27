[app]
title = Smart Monitor
package.name = smartmonitor
package.domain = org.abdo
source.dir = .
source.include_exts = py,png,jpg,spec
version = 0.1

# المتطلبات اللي هيسطبها في الـ APK
requirements = python3,kivy==2.3.0,requests,urllib3,certifi,idna

orientation = portrait
fullscreen = 0

# صلاحيات الكاميرا والإنترنت (أهم جزء)
android.permissions = INTERNET, CAMERA, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

# إعدادات الـ NDK والـ API اللي بتمنع الأخطاء
android.api = 31
android.minapi = 21
android.ndk = 23b
android.archs = arm64-v8a, armeabi-v7a

