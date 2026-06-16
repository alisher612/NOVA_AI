import requests

API_KEY = "f47df7b69f7c254032e0ebd3860f8417"

def get_weather(city="your city"):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        data = requests.get(url).json()

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]

        return f"The current temperature in {city} is {temperature} degree Celsius with {description}"

    except:
        return "Sorry, I could not fetch the weather."