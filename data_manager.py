import json
import os

class DataManager:
    def __init__(self, db_path="database.json"):
        self.db_path = db_path
        self.data = self.load_data()

    def load_data(self):
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"Database file {self.db_path} not found.")
        with open(self.db_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def get_greetings(self):
        return self.data.get("greetings", [])

    def get_faq(self):
        return self.data.get("faq", {})

    def get_default_response(self):
        return self.data.get("default_response", "عذراً، لم أفهم. حاول مرة أخرى.")

    def get_help_message(self):
        return self.data.get("help_message", "اكتب 'مساعدة' لعرض الخيارات.")