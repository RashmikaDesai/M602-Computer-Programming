import json
import os


class CityManager:
    def __init__(self, file_path="favorites.json"):
        self.file_path = file_path

    def load_cities(self):
        try:
            if not os.path.exists(self.file_path):
                return []

            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            if isinstance(data, list):
                return data
            return []
        except (json.JSONDecodeError, OSError):
            return []

    def save_cities(self, cities):
        try:
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump(cities, file, indent=4)
            return True
        except OSError:
            return False

    def add_city(self, city):
        city = city.strip()
        if not city:
            return False, "City name cannot be empty."

        cities = self.load_cities()

        if city.lower() in [c.lower() for c in cities]:
            return False, f"{city} is already in favorites."

        cities.append(city)
        cities.sort()

        if self.save_cities(cities):
            return True, f"{city} added to favorites."
        return False, "Failed to save favorite city."

    def remove_city(self, city):
        cities = self.load_cities()
        updated_cities = [c for c in cities if c.lower() != city.lower()]

        if len(updated_cities) == len(cities):
            return False, f"{city} not found in favorites."

        if self.save_cities(updated_cities):
            return True, f"{city} removed from favorites."
        return False, "Failed to remove favorite city."