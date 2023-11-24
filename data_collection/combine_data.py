import json
import matplotlib.pyplot as plt
from collections import defaultdict

def update_sources_files(f1, f2):
    '''
    Merge sources in f1 into sources in f2.
    '''
    sources_1 = json.load(open(f1, 'r'))
    sources_2 = json.load(open(f2, 'r'))

    for source in sources_1['sources']:
        if source['name'] not in sources_2:
            sources_2.append(source['name'])

    json.dump(list(sources_2), open(f2, 'w'))


def combine_json(f1, f2):
    '''
    Merge f1 into f2 with same JSON format as f2.
    '''
    articles_1 = json.load(open(f1, 'r'))
    articles_2 = json.load(open(f2, 'r'))

    for article in articles_1:
        new_format = {}
        new_format['author'] = article['author']
        new_format['title'] = article['title']
        new_format['description'] = article['description']
        new_format['url'] = article['url']
        new_format['source'] = article['source']['name']
        new_format['image'] = article['urlToImage']
        new_format['category'] = ""
        new_format['language'] = ""
        new_format['country'] = ""
        new_format['published_at'] = article['publishedAt']

        articles_2.append(new_format)

    json.dump(articles_2, open(f2, 'w'))

def remove_duplicate_articles(f):
    articles = json.load(open(f, 'r'))
    titles = set()
    no_duplicate_articles = []

    for article in articles:
        if article['title'] not in titles:
            titles.add(article['title'])
            no_duplicate_articles.append(article)

    json.dump(no_duplicate_articles, open(f, 'w'))

def get_source_counts(f):
    counts = defaultdict(int)
    articles = json.load(open(f, 'r'))

    for article in articles:
        counts[article['source']]+= 1 

    return counts

def plot_data(count_dict):
    # plot number of articles vs sources
    labels = list(count_dict.keys())
    values = list(count_dict.values())

    plt.figure(figsize=(30, 20))
    plt.barh(labels, values, color='skyblue')
    plt.xlabel('Number of Articles')
    plt.title('Distribution of Sampled Articles by Source')
    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig('Distribution-of-Sampled-Articles-plot.png')


if __name__ == "__main__":
    plot_data(get_source_counts('sampled_500_articles.json'))