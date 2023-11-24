import json
import random
from config import ALL_TSWIFT_ARTICLES_JSON, US_SOURCES_JSON, CA_SOURCES_JSON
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

def filter_articles_by_country(source_file, articles_file, output_file):
    with open(source_file, 'r') as file:
        sources = json.load(file)
    with open(articles_file, 'r') as file:
        all_articles = json.load(file)
    
    filtered_articles = [article for article in all_articles if article['source'] in sources]
    with open(output_file, 'w') as file:
        json.dump(filtered_articles, file, indent=4)
    
    print(f"Filtered {len(filtered_articles)} articles into {output_file}.")


if __name__ == "__main__":
    filter_articles_by_country(CA_SOURCES_JSON, ALL_TSWIFT_ARTICLES_JSON, 'ca_tswift.json')
    filter_articles_by_country(US_SOURCES_JSON, ALL_TSWIFT_ARTICLES_JSON, 'us_tswift.json')

    #now we can do the random sampling either for all north american articles or only those from us, or only those from ca
    # just change the name of the passing parameter
    # e.g: us articles: balanced_sampling('us_tswift.json')
    balanced_sampling(ALL_TSWIFT_ARTICLES_JSON)

    