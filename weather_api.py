import csv
import requests
from weather_data import WeatherData


class WeatherAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.current_url = "https://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

    def get_current_weather(self, city):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        try:
            response = requests.get(self.current_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if str(data.get("cod")) != "200":
                raise ValueError(data.get("message", "Unable to fetch weather data."))

            return WeatherData(
                city=data["name"],
                country=data["sys"]["country"],
                temperature=data["main"]["temp"],
                feels_like=data["main"]["feels_like"],
                humidity=data["main"]["humidity"],
                wind_speed=data["wind"]["speed"],
                description=data["weather"][0]["description"].title()
            )

        except requests.exceptions.Timeout:
            raise Exception("Request timed out. Please check your internet connection.")
        except requests.exceptions.ConnectionError:
            raise Exception("Connection error. Please check your internet connection.")
        except requests.exceptions.HTTPError:
            raise Exception("Invalid city name or API request failed.")
        except ValueError as e:
            raise Exception(str(e))
        except requests.exceptions.RequestException as e:
            raise Exception(f"An error occurred while fetching weather data: {e}")

    def get_forecast(self, city):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        try:
            response = requests.get(self.forecast_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if str(data.get("cod")) != "200":
                raise ValueError(data.get("message", "Unable to fetch forecast data."))

            forecast_list = []
            for item in data["list"][:8]:
                forecast_list.append({
                    "datetime": item["dt_txt"],
                    "temperature": item["main"]["temp"],
                    "description": item["weather"][0]["description"].title()
                })

            return forecast_list

        except requests.exceptions.Timeout:
            raise Exception("Request timed out while fetching forecast.")
        except requests.exceptions.ConnectionError:
            raise Exception("Connection error while fetching forecast.")
        except requests.exceptions.HTTPError:
            raise Exception("Invalid city name or forecast request failed.")
        except ValueError as e:
            raise Exception(str(e))
        except requests.exceptions.RequestException as e:
            raise Exception(f"An error occurred while fetching forecast: {e}")

    def export_forecast_to_csv(self, forecast_data, file_name="forecast_export.csv"):
        try:
            with open(file_name, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["DateTime", "Temperature (°C)", "Condition"])

                for item in forecast_data:
                    writer.writerow([
                        item["datetime"],
                        item["temperature"],
                        item["description"]
                    ])

            return True, f"Forecast exported successfully to {file_name}"
        except OSError:
            return False, "Failed to export forecast to CSV."