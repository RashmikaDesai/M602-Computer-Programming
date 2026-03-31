import tkinter as tk
from gui import WeatherDashboardGUI


def main():
    api_key = "fd55f35201d24eadb47d3effd11be5bc"

    root = tk.Tk()
    app = WeatherDashboardGUI(root, api_key)
    root.mainloop()


if __name__ == "__main__":
    main()