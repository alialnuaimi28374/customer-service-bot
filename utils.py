import datetime
import os

class Logger:
    def __init__(self, log_dir="logs"):
        self.log_dir = log_dir
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

    def log_conversation(self, user_id, user_msg, bot_response):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file = os.path.join(self.log_dir, f"session_{datetime.date.today()}.log")
        with open(log_file, "a", encoding='utf-8') as f:
            f.write(f"[{timestamp}] [{user_id}] Q: {user_msg}\n")
            f.write(f"[{timestamp}] [{user_id}] A: {bot_response}\n\n")

def format_bot_message(text):
    border = "=" * 60
    return f"\n{border}\n🤖 بوت خدمة العملاء:\n{text}\n{border}\n"