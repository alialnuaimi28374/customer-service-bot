import sys
from chat_handler import ChatHandler
from utils import Logger, format_bot_message

class CustomerServiceBot:
    def __init__(self):
        self.handler = ChatHandler()
        self.logger = Logger()
        self.user_id = "terminal_user"

    def run_console(self):
        print("\n" + "="*60)
        print("🌟 مرحباً بك في خدمة عملاء الشركة - النسخة الرسمية 🌟")
        print("="*60)
        print("لإنهاء المحادثة اكتب 'خروج' أو 'exit' في أي وقت.\n")

        welcome_response = self.handler.get_response("مرحباً")
        print(format_bot_message(welcome_response))

        while True:
            try:
                user_input = input("👤 أنت: ").strip()
                if user_input.lower() in ["خروج", "exit", "quit"]:
                    print(format_bot_message("شكراً لتواصلك. نتمنى لك يوماً سعيداً 👋"))
                    break

                if not user_input:
                    continue

                bot_reply = self.handler.get_response(user_input)
                formatted_reply = format_bot_message(bot_reply)
                print(formatted_reply)

                self.logger.log_conversation(self.user_id, user_input, bot_reply)

            except KeyboardInterrupt:
                print("\n\n" + format_bot_message("تم إنهاء المحادثة بواسطتك. مع السلامة."))
                break
            except Exception as e:
                error_msg = f"حدث خطأ تقني. الرجاء المحاولة لاحقاً. (الخطأ: {str(e)})"
                print(format_bot_message(error_msg))
                self.logger.log_conversation(self.user_id, user_input, f"ERROR: {str(e)}")

if __name__ == "__main__":
    bot = CustomerServiceBot()
    bot.run_console()