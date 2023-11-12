import requests
import json

URL_TEMPLATE = "https://newsapi.org/v2/everything?q={}&apiKey={}"

def fetch_articles(api_key, news_keywords):
    keywords = "+".join(news_keywords)
    url = URL_TEMPLATE.format(keywords, api_key)

    response = requests.get(url).json()

    json.dump(response, open('500_tswift_articles.json', 'w'))

if __name__ == "__main__":
    fetch_articles(['taylor', 'swift']) # need to also pass in api key