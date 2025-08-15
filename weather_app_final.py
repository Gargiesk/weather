import tkinter as tk
from tkinter import ttk, messagebox
import requests

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.geometry("400x400")
        self.api_key = "3b635bec60f93b07cb85151d38b91a5a"
        
        # Set background color
        self.root.configure(bg='#f0f0f0')
        
        # Create GUI elements
        self.create_widgets()
    
    def create_widgets(self):
        # Title Label
        title_label = tk.Label(self.root, text="Weather Forecast", font=("Helvetica", 20, "bold"), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # City Entry Frame
        entry_frame = tk.Frame(self.root, bg='#f0f0f0')
        entry_frame.pack(pady=10)
        
        tk.Label(entry_frame, text="Enter City:", font=("Helvetica", 12), bg='#f0f0f0').pack(side=tk.LEFT, padx=5)
        
        self.city_entry = tk.Entry(entry_frame, font=("Helvetica", 12), width=20)
        self.city_entry.pack(side=tk.LEFT, padx=5)
        
        # Search Button
        search_button = tk.Button(self.root, text="Get Weather", command=self.get_weather,
                                font=("Helvetica", 12), bg='#4CAF50', fg='white')
        search_button.pack(pady=10)
        
        # Weather Display Frame
        self.weather_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.weather_frame.pack(pady=20)
        
        # Create weather display labels (initially empty)
        self.location_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 16, "bold"), bg='#f0f0f0')
        self.location_label.pack()
        
        self.temp_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 14), bg='#f0f0f0')
        self.temp_label.pack()
        
        self.weather_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 14), bg='#f0f0f0')
        self.weather_label.pack()
        
        self.humidity_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 14), bg='#f0f0f0')
        self.humidity_label.pack()
        
        self.wind_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 14), bg='#f0f0f0')
        self.wind_label.pack()
    
    def get_weather(self):
        city = self.city_entry.get()
        if not city:
            messagebox.showerror("Error", "Please enter a city name")
            return
        
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200:
                self.display_weather(data)
            else:
                messagebox.showerror("Error", f"Could not retrieve weather data: {data.get('message', 'Unknown error')}")
                
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Error", f"Failed to connect to weather service: {str(e)}")
    
    def display_weather(self, data):
        # Clear previous weather data
        for widget in self.weather_frame.winfo_children():
            widget.config(text="")
        
        # Display new weather data
        self.location_label.config(text=f"{data['name']}, {data['sys']['country']}")
        self.temp_label.config(text=f"Temperature: {data['main']['temp']}°C")
        self.weather_label.config(text=f"Weather: {data['weather'][0]['description'].capitalize()}")
        self.humidity_label.config(text=f"Humidity: {data['main']['humidity']}%")
        self.wind_label.config(text=f"Wind Speed: {data['wind']['speed']} m/s")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
