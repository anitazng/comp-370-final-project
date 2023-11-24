import json
import csv

def get_annotation_format(f):
    articles = json.load(open(f, 'r'))

    with open('data.tsv', 'w', newline='') as tsvfile:
        writer = csv.writer(tsvfile, delimiter='\t', lineterminator='\n')
        writer.writerow(['title', 'description', 'url', 'topic'])

        for article in articles:
            writer.writerow([article['title'], article['description'], article['url']])

if __name__ == "__main__":
    get_annotation_format('sampled_500_articles.json')