import requests

API_KEY = "ddae88ebdcc743efb867e5cff02abc38"

def get_news():
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"
        data = requests.get(url).json()

        headlines = []

        for article in data["articles"][:5]:
            headlines.append(article["title"])

        return "Here are the top news headlines: " + ". ".join(headlines)

    except:
        return "Sorry, I could not fetch the news."