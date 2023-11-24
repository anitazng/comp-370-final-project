import requests
import json
import matplotlib.pyplot as plt
from collections import defaultdict

ARTICLE_TEMPLATE_URL = 'http://api.mediastack.com/v1/news?access_key={}&keywords=Taylor%20Swift&languages=en&limit=100&offset={}'

def post_process_filter(articles):
    return [article for article in articles if "Taylor Swift" in article['title'] or "Taylor Swift" in article.get('description', '')]


def fetch_articles_and_sources(api_key):
    response = []
    us_sources = set()
    ca_sources = set()
    for country in ['us', 'ca']:
        for i in range(0, 1000, 100): 
            url = ARTICLE_TEMPLATE_URL.format(api_key, i) + "&countries=" + country
            articles = requests.get(url).json().get('data', [])
            
            #post_process_filter
            articles = post_process_filter(articles)
            response.extend(articles)

            for article in articles:
                if country == 'us':
                    us_sources.add(article['source'])
                elif country == 'ca':
                    ca_sources.add(article['source'])


    print(len(response))
    json.dump(response, open('tswift_articles_mediastack.json', 'w'))
    json.dump(list(us_sources), open('us_sources.json', 'w'))
    json.dump(list(ca_sources), open('ca_sources.json', 'w'))

if __name__ == "__main__":

    fetch_articles_and_sources('d73e00f3de9e8a2d839dbd557fbf978b') # need to pass in api key
    counts = defaultdict(int)

    with open('tswift_articles_mediastack.json', 'r') as f:
        data = json.load(f)

        for article in data:
            counts[article['source']]+= 1 

    print(counts)

    # plot_data(counts)
