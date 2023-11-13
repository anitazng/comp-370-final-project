import requests
import json

ARTICLE_TEMPLATE_URL = "https://newsapi.org/v2/everything?q=taylor+swift&sources={}&apiKey={}"
SOURCE_TEMPLATE_URL = "https://newsapi.org/v2/top-headlines/sources?country={}&apiKey={}" # only fetch north american sources

def fetch_articles(sources, api_key):
    keywords = ",".join(sources)
    url = ARTICLE_TEMPLATE_URL.format(keywords, api_key)

    response = requests.get(url).json()

    json.dump(response, open('500_tswift_articles.json', 'w'))

def fetch_sources(country_code, api_key):
    url = SOURCE_TEMPLATE_URL.format(country_code, api_key)
    
    response = requests.get(url).json()
    json.dump(response, open(f'{country_code}_sources.json', 'w'))

    print(len(response['sources']))

if __name__ == "__main__":
    fetch_articles() # need to pass in list of sources (max 20) and also api key