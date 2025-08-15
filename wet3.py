import requests  # Import the requests library to make HTTP requests

def get_weather(city, api_key):
    """
    Fetches the weather data for a given city using the OpenWeatherMap API.

    Parameters:
    city (str): The name of the city to get the weather for.
    api_key (str): Your OpenWeatherMap API key.

    Returns:
    dict: A dictionary containing weather data if successful, None otherwise.
    """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()  # Return the JSON response as a dictionary
    else:
        print("Error:", response.status_code)  # Print the error code if the request failed
        return None  # Return None if there was an error

def display_weather(weather_data):
    """
    Displays the weather information in a readable format.

    Parameters:
    weather_data (dict): The weather data dictionary returned by the API.
    """
    city = weather_data['name']  # Get the city name
    temperature = weather_data['main']['temp']  # Get the temperature
    weather_description = weather_data['weather'][0]['description']  # Get the weather description

    print(f"Weather in {city}:\nTemperature: {temperature}°C\nDescription: {weather_description.capitalize()}")

def main():
    api_key = "3b635bec60f93b07cb85151d38b91a5a"  # Your provided API key
    city = input("Enter the city name: ")  # Prompt the user to enter a city name

    # Get the weather data for the specified city
    weather_data = get_weather(city, api_key)
    
    # If weather data is returned, display it
    if weather_data:
        display_weather(weather_data)

if __name__ == "__main__":
    main()
