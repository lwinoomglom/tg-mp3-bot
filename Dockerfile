FROM python:3.10-slim

# Linux updates နှင့် FFmpeg ကို အသေအချာ သွင်းခြင်း
RUN apt-get update && apt-get install -y ffmpeg curl && apt-get clean

WORKDIR /app

# Dependency များ သွင်းခြင်း
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ကုဒ်ဖိုင်အားလုံးကို ကူးယူခြင်း
COPY . .

# Bot ကို စတင် run ခြင်း (လမ်းကြောင်းကို အသေ သတ်မှတ်ပေးလိုက်တာပါ)
CMD ["python3", "bot.py"]
