import requests  # For making API requests
import tkinter as tk  # For GUI
from tkinter import messagebox  # For error messages
from PIL import Image, ImageTk  # For weather icons (requires pillow: pip install pillow)

class WeatherApp:
    def __init__(self, root):
        """Initialize the main application window"""
        self.root = root
        self.root.title("Weather Forecast")  # Set window title
        self.root.geometry("400x500")  # Set window size
        self.root.resizable(False, False)  # Make window non-resizable
        self.api_key = "3b635bec60f93b07cb85151d38b91a5aY"  # Replace with your OpenWeatherMap API key
        
        # Configure theme colors
        self.bg_color = "#f0f8ff"  # Alice blue background
        self.text_color = "#333333"  # Dark gray text
        self.highlight_color = "blue"  # Blue for highlights
        
        self.setup_ui()  # Build the interface
    
    def setup_ui(self):
        """Create and arrange all GUI elements"""
        # Configure main window background
        self.root.configure(bg=self.bg_color)
        
        # Header Frame
        header_frame = tk.Frame(self.root, bg=self.bg_color)
        header_frame.pack(pady=20)
        
        # Application title
        title_label = tk.Label(
            header_frame,
            text="Weather Forecast",
            font=("Helvetica", 20, "bold"),
            fg=self.highlight_color,
            bg=self.bg_color
        )
        title_label.pack()
        
        # Search Frame
        search_frame = tk.Frame(self.root, bg=self.bg_color)
        search_frame.pack(pady=10)
        
        # Entry for city name
        self.city_entry = tk.Entry(
            search_frame,
            font=("Helvetica", 12),
            width=25,
            relief=tk.GROOVE,
            borderwidth=2
        )
        self.city_entry.pack(side=tk.LEFT, padx=5)
        
        # Search button
        search_btn = tk.Button(
            search_frame,
            text="Search",
            command=self.fetch_weather,
            bg=self.highlight_color,
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief=tk.RAISED,
            borderwidth=2
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        # Weather Display Frame
        self.weather_frame = tk.Frame(
            self.root,
            bg=self.bg_color,
            relief=tk.GROOVE,
            borderwidth=2
        )
        self.weather_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Initially hide weather frame until data is loaded
        self.weather_frame.pack_forget()
        
        # Add empty labels that will be populated with weather data
        self.city_label = tk.Label(
            self.weather_frame,
            font=("Helvetica", 16, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.city_label.pack(pady=10)
        
        self.temp_label = tk.Label(
            self.weather_frame,
            font=("Helvetica", 24),
            bg=self.bg_color,
            fg=self.highlight_color
        )
        self.temp_label.pack()
        
        self.icon_label = tk.Label(self.weather_frame, bg=self.bg_color)
        self.icon_label.pack()
        
        self.desc_label = tk.Label(
            self.weather_frame,
            font=("Helvetica", 12),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.desc_label.pack()
        
        # Additional weather details frame
        details_frame = tk.Frame(self.weather_frame, bg=self.bg_color)
        details_frame.pack(pady=20)
        
        self.humidity_label = tk.Label(
            details_frame,
            font=("Helvetica", 10),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.humidity_label.pack(side=tk.LEFT, padx=10)
        
        self.wind_label = tk.Label(
            details_frame,
            font=("Helvetica", 10),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.wind_label.pack(side=tk.LEFT, padx=10)
    
    def fetch_weather(self):
        """Fetch weather data from OpenWeatherMap API"""
        city = self.city_entry.get().strip()  # Get city name from entry
        
        if not city:  # If city field is empty
            messagebox.showwarning("Input Error", "Please enter a city name")
            return
        
        try:
            # Construct API URL
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url)  # Make API request
            response.raise_for_status()  # Raise exception for HTTP errors
            
            weather_data = response.json()  # Parse JSON response
            self.display_weather(weather_data)  # Update UI with weather data
            
        except requests.exceptions.RequestException as e:
            messagebox.showerror("API Error", f"Failed to fetch weather data: {str(e)}")
    
    def display_weather(self, data):
        """Update the UI with weather data"""
        # Extract data from API response
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        description = data['weather'][0]['description'].capitalize()
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        icon_code = data['weather'][0]['icon']
        
        # Update labels with weather data
        self.city_label.config(text=f"{city}, {country}")
        self.temp_label.config(text=f"{temp}°C")
        self.desc_label.config(text=description)
        self.humidity_label.config(text=f"Humidity: {humidity}%")
        self.wind_label.config(text=f"Wind: {wind_speed} m/s")
        
        # Try to load weather icon (using a placeholder if unavailable)
        try:
            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            icon_data = requests.get(icon_url, stream=True).content
            
            icon_image = Image.open(requests.get(icon_url, stream=True).raw)
            icon_image = icon_image.resize((100, 100), Image.LANCZOS)  # Resize the image
            self.weather_icon = ImageTk.PhotoImage(icon_image)
            self.icon_label.config(image=self.weather_icon)
        except Exception:
            # Show text if icon can't be loaded
            self.icon_label.config(text="No icon available", font=("Helvetica", 8))
        
        # Show the weather frame (was hidden initially)
        self.weather_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

# Main program execution
if __name__ == "__main__":
    root = tk.Tk()  # Create main window
    app = WeatherApp(root)  # Create application instance
    root.mainloop()  # Start the GUI event loop
