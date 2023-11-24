import json
import random
from data_collection.newsapi_collector import fetch_articles

def balanced_sampling(file_path, sample_size = 500):

    with open(file_path, 'r') as file:
        country_articles = json.load(file)
    
    counts = {}

    for article in country_articles:
        if article['source']['id'] not in counts:
            counts[article['source']['id']] = 1
        else:
            counts[article['source']['id']] += 1 

    # Create a pool of articles for each source
    source_articles = {}
    for source_id in counts:
        source_articles[source_id] = [article for article in country_articles if article['source']['id'] == source_id]
    
    # Sampling process
    sampled_articles = []
    while len(sampled_articles) < sample_size:
        min_articles = min(value for value in counts.values() if value > 0)
        for source_id in source_articles:
            if counts[source_id] > 0:

                if min_articles == counts[source_id]:
                    sampled = source_articles[source_id]
                else:
                    sampled = random.sample(source_articles[source_id], min_articles)
                sampled_articles.extend(sampled)

                source_articles[source_id] = [article for article in source_articles[source_id] if article not in sampled]
                counts[source_id] -= min_articles


    # Save the sampled articles
    with open('sampled_500_ca_articles.json', 'w') as file:
        json.dump(sampled_articles[:sample_size], file)  # Trim to exact sample size if over

    print(f"Total articles sampled: {len(sampled_articles[:sample_size])}")


if __name__ == "__main__":
    # Load the Canadian articles data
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

    # modify the all_sources based on the country we selected, ca or us
    # after the modification, fetch the articles to create 500_tswift_articles.json

    # uncomment the below comment after finish selecting the country
    # fetch_articles(all_sources, 'your_api_key')

    balanced_sampling('500_tswift_articles.json')
