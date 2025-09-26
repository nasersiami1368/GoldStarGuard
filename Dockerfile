# استفاده از تصویر رسمی پایتون
FROM python:3.11-slim

# نصب پکیج‌ها
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# کپی کل پروژه
COPY . .

# اجرای ربات
CMD ["python", "src/main.py"]
