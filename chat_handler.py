import re
from data_manager import DataManager

class ChatHandler:
    def __init__(self):
        self.db = DataManager()
        self.session_active = True

    def normalize_text(self, text):
        text = text.lower().strip()
        text = re.sub(r'[؟؟!.,،]', '', text)
        return text

    def classify_intent(self, user_input):
        normalized = self.normalize_text(user_input)

        # التحقق من التحية
        if any(greeting in normalized for greeting in self.db.get_greetings()):
            return "greeting"

        # التحقق من المساعدة
        if normalized in ["مساعدة", "help", "خيارات", "قائمة", "menu"]:
            return "help"

        # مطابقة الكلمات المفتاحية
        faq = self.db.get_faq()
        for intent, details in faq.items():
            for keyword in details.get("keywords", []):
                if keyword in normalized:
                    return intent

        return "unknown"

    def get_response(self, user_input):
        intent = self.classify_intent(user_input)

        if intent == "greeting":
            return "🌟 أهلاً بك في خدمة عملاء الشركة. كيف يمكنني مساعدتك اليوم؟ (اكتب 'مساعدة' لعرض الخدمات)"

        if intent == "help":
            return self.db.get_help_message()

        if intent != "unknown":
            faq = self.db.get_faq()
            return faq[intent]["response"]

        return self.db.get_default_response()