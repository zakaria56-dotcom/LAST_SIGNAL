import json
import os


class SaveSystem:
    SAVE_PATH = os.path.join(os.path.dirname(__file__), "save_data.json")

    def save(self, data):
        try:
            with open(self.SAVE_PATH, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
        except OSError:
            pass

    def load(self):
        try:
            with open(self.SAVE_PATH, "r", encoding="utf-8") as file:
                return json.load(file)
        except OSError:
            return {}
