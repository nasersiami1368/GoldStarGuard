# GoldStarGuardBot

## توضیح
ربات مدیریت گروه و ضد اسپم حرفه‌ای، پشتیبانی از قفل‌ها، اخطار، فلود و پیام همگانی.  
دو زبانه (فارسی و انگلیسی) و متصل به Supabase.

## نصب

1. کلون کردن پروژه:
git clone https://github.com/YOUR_USERNAME/GoldStarGuardBot.git
cd GoldStarGuardBot

2. ساخت virtualenv و نصب پکیج‌ها:
python -m venv venv
source venv/bin/activate  # لینوکس / مک
venv\Scripts\activate     # ویندوز
pip install -r requirements.txt

3. ساخت فایل `.env` بر اساس `.env.example` و جایگذاری مقادیر واقعی

4. اجرای ربات:
python src/main.py

## Docker
docker-compose up -d --build
