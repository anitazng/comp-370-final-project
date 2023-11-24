import requests
import json
import matplotlib.pyplot as plt

ARTICLE_TEMPLATE_URL = "https://newsapi.org/v2/everything?q=taylor+swift&searchIn=title,description&from=2023-10-20&sources={}&apiKey={}&page={}"
SOURCE_TEMPLATE_URL = "https://newsapi.org/v2/top-headlines/sources?country={}&apiKey={}" # only fetch north american sources

def fetch_articles(sources_lists, api_key):
    response = []

    for source_list in sources_lists:
        sources = ",".join(source_list)
        for i in range(1, 6): # only 100 results per page, so we need to look at more pages
            url = ARTICLE_TEMPLATE_URL.format(sources, api_key, str(i))
            articles = requests.get(url).json()['articles']
            response.extend(articles)

    print(len(response))
    json.dump(response, open('tswift_articles_title_description.json', 'a'))

def fetch_sources(country_code, api_key):
    url = SOURCE_TEMPLATE_URL.format(country_code, api_key)
    
    response = requests.get(url).json()
    json.dump(response, open(f'{country_code}_sources.json', 'w'))

    print(len(response['sources']))

def plot_data(count_dict):
    # plot number of articles vs sources
    labels = list(count_dict.keys())
    values = list(count_dict.values())

    plt.figure(figsize=(12, 8))
    plt.barh(labels, values, color='skyblue')
    plt.xlabel('Number of Articles')
    plt.title('Distribution of All Articles by Source')
    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig('plots/Distribution-of-All-Articles-with-title-description-plot.png')

if __name__ == "__main__":
    us_sources = []
    ca_sources = []
    all_sources = []

    us_sources_data = json.load(open('us_sources.json', 'r'))
    for source in us_sources_data['sources']:
        us_sources.append(source['id'])

    ca_sources_data = json.load(open('ca_sources.json', 'r'))
    for source in ca_sources_data['sources']:
        ca_sources.append(source['id'])

    all_sources.append(us_sources[0:20])
    all_sources.append(us_sources[20:40])
    all_sources.append(us_sources[40:])
    all_sources[2].extend(ca_sources)

    # get counts of articles from each source
    counts = {}

    with open('tswift_articles_title_description.json', 'r') as f:
        data = json.load(f)

        for article in data:
            if article['source']['id'] not in counts:
                counts[article['source']['id']] = 1
            else:
                counts[article['source']['id']] += 1 
    
    plot_data(counts)