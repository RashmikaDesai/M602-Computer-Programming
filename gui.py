import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import matplotlib.pyplot as plt

from weather_api import WeatherAPI
from city_manager import CityManager
from history_manager import HistoryManager


class WeatherDashboardGUI:
    def __init__(self, root, api_key):
        self.root = root
        self.root.title("Weather Dashboard")
        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)
        self.root.configure(bg="#dbe7f3")

        self.weather_api = WeatherAPI(api_key)
        self.city_manager = CityManager()
        self.history_manager = HistoryManager()

        self.forecast_cache = []
        self.current_city = ""

        self.create_widgets()
        self.load_favorites()
        self.load_history()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="Weather Dashboard",
            font=("Arial", 28, "bold"),
            bg="#dbe7f3",
            fg="#173f7a"
        )
        title.pack(pady=12)

        top_frame = tk.Frame(self.root, bg="#dbe7f3")
        top_frame.pack(pady=5)

        self.city_entry = tk.Entry(top_frame, width=30, font=("Arial", 15))
        self.city_entry.grid(row=0, column=0, padx=8, pady=8)

        search_btn = tk.Button(
            top_frame,
            text="Search Weather",
            font=("Arial", 12, "bold"),
            bg="#43a047",
            fg="white",
            padx=12,
            command=self.search_weather
        )
        search_btn.grid(row=0, column=1, padx=5)

        add_favorite_btn = tk.Button(
            top_frame,
            text="Add to Favorites",
            font=("Arial", 12, "bold"),
            bg="#1e88e5",
            fg="white",
            padx=12,
            command=self.add_favorite
        )
        add_favorite_btn.grid(row=0, column=2, padx=5)

        remove_favorite_btn = tk.Button(
            top_frame,
            text="Remove Favorite",
            font=("Arial", 12, "bold"),
            bg="#f4511e",
            fg="white",
            padx=12,
            command=self.remove_favorite
        )
        remove_favorite_btn.grid(row=0, column=3, padx=5)

        chart_btn = tk.Button(
            top_frame,
            text="Show Chart",
            font=("Arial", 12, "bold"),
            bg="#fb8c00",
            fg="white",
            padx=12,
            command=self.show_chart
        )
        chart_btn.grid(row=0, column=4, padx=5)

        export_btn = tk.Button(
            top_frame,
            text="Export Forecast CSV",
            font=("Arial", 12, "bold"),
            bg="#6a1b9a",
            fg="white",
            padx=12,
            command=self.export_forecast
        )
        export_btn.grid(row=0, column=5, padx=5)

        content_frame = tk.Frame(self.root, bg="#dbe7f3")
        content_frame.pack(fill="both", expand=True, padx=15, pady=10)

        left_frame = tk.Frame(content_frame, bg="#dbe7f3")
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

        right_frame = tk.Frame(content_frame, bg="#dbe7f3", width=300)
        right_frame.pack(side="right", fill="y")

        current_frame = tk.LabelFrame(
            left_frame,
            text="Current Weather",
            font=("Arial", 14, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        current_frame.pack(fill="x", pady=(0, 10))

        self.current_weather_text = tk.Text(
            current_frame,
            height=8,
            font=("Arial", 13),
            wrap="word"
        )
        self.current_weather_text.pack(fill="x")

        forecast_frame = tk.LabelFrame(
            left_frame,
            text="Forecast",
            font=("Arial", 14, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        forecast_frame.pack(fill="both", expand=True)

        self.forecast_text = tk.Text(
            forecast_frame,
            height=20,
            font=("Arial", 12),
            wrap="word"
        )
        self.forecast_text.pack(fill="both", expand=True)

        favorites_frame = tk.LabelFrame(
            right_frame,
            text="Favorite Cities",
            font=("Arial", 13, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        favorites_frame.pack(fill="x", pady=(0, 10))

        self.favorites_listbox = tk.Listbox(
            favorites_frame,
            height=10,
            font=("Arial", 12)
        )
        self.favorites_listbox.pack(fill="x")
        self.favorites_listbox.bind("<Double-Button-1>", self.load_selected_favorite)

        history_frame = tk.LabelFrame(
            right_frame,
            text="Search History",
            font=("Arial", 13, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        history_frame.pack(fill="both", expand=True)

        self.history_listbox = tk.Listbox(
            history_frame,
            height=18,
            font=("Arial", 11)
        )
        self.history_listbox.pack(fill="both", expand=True)

        clear_history_btn = tk.Button(
            right_frame,
            text="Clear History",
            font=("Arial", 11, "bold"),
            bg="#757575",
            fg="white",
            command=self.clear_history
        )
        clear_history_btn.pack(fill="x", pady=8)

        self.status_var = tk.StringVar()
        self.status_var.set("Ready")

        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            anchor="w",
            font=("Arial", 11),
            bg="#c5d6e8",
            fg="black",
            padx=10
        )
        status_bar.pack(fill="x", side="bottom")

    def search_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        try:
            self.status_var.set(f"Fetching weather data for {city}...")
            self.root.update_idletasks()

            current_weather = self.weather_api.get_current_weather(city)
            forecast = self.weather_api.get_forecast(city)

            self.current_city = current_weather.city
            self.forecast_cache = forecast

            self.current_weather_text.delete("1.0", tk.END)
            self.current_weather_text.insert(tk.END, str(current_weather))

            self.forecast_text.delete("1.0", tk.END)
            for item in forecast:
                self.forecast_text.insert(
                    tk.END,
                    f"{item['datetime']} | {item['temperature']}°C | {item['description']}\n"
                )

            self.history_manager.add_history(self.current_city)
            self.load_history()

            self.status_var.set(f"Weather loaded successfully for {self.current_city}")

        except Exception as e:
            self.status_var.set("Error loading weather data")
            messagebox.showerror("Weather Error", str(e))

    def add_favorite(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name first.")
            return

        success, message = self.city_manager.add_city(city)
        if success:
            self.load_favorites()
            self.status_var.set(message)
            messagebox.showinfo("Success", message)
        else:
            self.status_var.set(message)
            messagebox.showwarning("Notice", message)

    def remove_favorite(self):
        selected = self.favorites_listbox.curselection()

        if not selected:
            messagebox.showwarning("Selection Error", "Please select a favorite city to remove.")
            return

        city = self.favorites_listbox.get(selected[0])
        success, message = self.city_manager.remove_city(city)

        if success:
            self.load_favorites()
            self.status_var.set(message)
            messagebox.showinfo("Success", message)
        else:
            self.status_var.set(message)
            messagebox.showwarning("Notice", message)

    def load_favorites(self):
        self.favorites_listbox.delete(0, tk.END)
        cities = self.city_manager.load_cities()
        for city in cities:
            self.favorites_listbox.insert(tk.END, city)

    def load_selected_favorite(self, event=None):
        selected = self.favorites_listbox.curselection()
        if selected:
            city = self.favorites_listbox.get(selected[0])
            self.city_entry.delete(0, tk.END)
            self.city_entry.insert(0, city)
            self.search_weather()

    def load_history(self):
        self.history_listbox.delete(0, tk.END)
        history = self.history_manager.load_history()
        for item in reversed(history[-30:]):
            self.history_listbox.insert(tk.END, item.strip())

    def clear_history(self):
        success = self.history_manager.clear_history()
        if success:
            self.load_history()
            self.status_var.set("Search history cleared")
            messagebox.showinfo("Success", "Search history cleared successfully.")
        else:
            messagebox.showerror("Error", "Failed to clear search history.")

    def show_chart(self):
        if not self.forecast_cache:
            messagebox.showwarning("No Data", "Please search for a city first.")
            return

        times = [item["datetime"] for item in self.forecast_cache]
        temperatures = [item["temperature"] for item in self.forecast_cache]

        plt.figure(figsize=(10, 5))
        plt.plot(times, temperatures, marker="o")
        plt.title(f"Temperature Trend - {self.current_city}")
        plt.xlabel("Date and Time")
        plt.ylabel("Temperature (°C)")
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def export_forecast(self):
        if not self.forecast_cache:
            messagebox.showwarning("No Data", "Please search for a city first.")
            return

        success, message = self.weather_api.export_forecast_to_csv(self.forecast_cache)
        if success:
            self.status_var.set(message)
            messagebox.showinfo("Export Success", message)
        else:
            self.status_var.set(message)
            messagebox.showerror("Export Error", message)