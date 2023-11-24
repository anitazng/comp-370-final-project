import json
import random
from config import ALL_TSWIFT_ARTICLES_JSON
#from data_collection.newsapi_collector import fetch_articles

def balanced_sampling(file_path, sample_size = 500):

    with open(file_path, 'r') as file:
        country_articles = json.load(file)
    
    counts = {}

    for article in country_articles:
        if article['source'] not in counts:
            counts[article['source']] = 1
        else:
            counts[article['source']] += 1 

    # Create a pool of articles for each source
    source_articles = {}
    for source_id in counts:
        source_articles[source_id] = [article for article in country_articles if article['source'] == source_id]
    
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
    with open('sampled_500_articles.json', 'w') as file:
        json.dump(sampled_articles[:sample_size], file)  # Trim to exact sample size if over

    print(f"Total articles sampled: {len(sampled_articles[:sample_size])}")


if __name__ == "__main__":
    balanced_sampling(ALL_TSWIFT_ARTICLES_JSON)

    