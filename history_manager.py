import os
from datetime import datetime


class HistoryManager:
    def __init__(self, file_path="search_history.txt"):
        self.file_path = file_path

    def add_history(self, city):
        try:
            with open(self.file_path, "a", encoding="utf-8") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"{timestamp} - {city}\n")
            return True
        except OSError:
            return False

    def load_history(self):
        try:
            if not os.path.exists(self.file_path):
                return []

            with open(self.file_path, "r", encoding="utf-8") as file:
                return file.readlines()
        except OSError:
            return []

    def clear_history(self):
        try:
            with open(self.file_path, "w", encoding="utf-8") as file:
                file.write("")
            return True
        except OSError:
            return False