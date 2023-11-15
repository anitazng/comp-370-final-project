import requests
import json

ARTICLE_TEMPLATE_URL = "https://newsapi.org/v2/everything?q=taylor+swift&from=2023-10-15&sources={}&apiKey={}&page={}"
SOURCE_TEMPLATE_URL = "https://newsapi.org/v2/top-headlines/sources?country={}&apiKey={}" # only fetch north american sources

def fetch_articles(sources, api_key):
    sources = ",".join(sources)
    response = []

    for i in range(1, 6): # only 100 results per page, so we need to look at 5 pages
        url = ARTICLE_TEMPLATE_URL.format(sources, api_key, str(i))
        articles = requests.get(url).json()['articles']
        response.extend(articles)

    json.dump(response, open('500_tswift_articles.json', 'w'))

def fetch_sources(country_code, api_key):
    url = SOURCE_TEMPLATE_URL.format(country_code, api_key)
    
    response = requests.get(url).json()
    json.dump(response, open(f'{country_code}_sources.json', 'w'))

    print(len(response['sources']))

if __name__ == "__main__":
    fetch_articles() # need to pass in list of sources (max 20) and also api key