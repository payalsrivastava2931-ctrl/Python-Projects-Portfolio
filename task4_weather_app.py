import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Kripya city ka naam likhein!")
        return

    try:
        # Step 1: City ka latitude & longitude nikalna (Open-Meteo Geocoding API)
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_res = requests.get(geo_url, timeout=10).json()

        if "results" not in geo_res or len(geo_res["results"]) == 0:
            result_label.config(text="City nahi mili! Sahi naam likhein.")
            return

        location = geo_res["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        city_name = location.get("name", city)
        country = location.get("country", "")

        # Step 2: Real-time weather fetch karna
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&current=temperature_2m,"
            f"relative_humidity_2m,wind_speed_10m"
        )
        weather_res = requests.get(weather_url, timeout=10).json()
        current = weather_res["current"]

        temp = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind = current["wind_speed_10m"]

        output = (
            f"City: {city_name}, {country}\n\n"
            f"Temperature: {temp} °C\n"
            f"Humidity: {humidity} %\n"
            f"Wind Speed: {wind} km/h"
        )
        result_label.config(text=output)

    except requests.exceptions.RequestException:
        messagebox.showerror("Network Error", "Internet connection check karein!")
    except Exception as e:
        messagebox.showerror("Error", f"Kuch gadbad ho gayi: {e}")

# GUI Setup
root = tk.Tk()
root.title("Weather Information App")
root.geometry("340x360")
root.configure(bg="#1e293b")

title_label = tk.Label(
    root,
    text="Weather Information App",
    font=("Arial", 16, "bold"),
    bg="#1e293b",
    fg="white"
)
title_label.pack(pady=18)

city_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center",
    bd=0
)
city_entry.pack(fill="x", padx=25, pady=8, ipady=6)
city_entry.insert(0, "Gorakhpur")

search_btn = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 13, "bold"),
    bg="#3b82f6",
    fg="white",
    relief="flat",
    command=get_weather
)
search_btn.pack(pady=12, ipadx=15, ipady=5)

result_label = tk.Label(
    root,
    text="City enter karke button dabayein",
    font=("Arial", 13),
    bg="#1e293b",
    fg="#e2e8f0",
    justify="center"
)
result_label.pack(pady=20)

root.mainloop()
