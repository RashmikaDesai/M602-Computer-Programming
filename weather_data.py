class WeatherData:
    def __init__(self, city, country, temperature, feels_like, humidity, wind_speed, description):
        self.city = city
        self.country = country
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.description = description

    def __str__(self):
        return (
            f"{self.city}, {self.country}\n"
            f"Temperature: {self.temperature}°C\n"
            f"Feels Like: {self.feels_like}°C\n"
            f"Humidity: {self.humidity}%\n"
            f"Wind Speed: {self.wind_speed} m/s\n"
            f"Condition: {self.description}"
        )