import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import json

# Load the data from data.tsv
df = pd.read_csv('data.tsv', delimiter='\t')

# Create a TfidfVectorizer
vectorizer = TfidfVectorizer(stop_words='english')

# Fit and transform the descriptions to obtain the TF-IDF matrix
tfidf_matrix = vectorizer.fit_transform(df['description'])

# Assign the TF-IDF matrix to the 'tfidf' column in the DataFrame
df['tfidf'] = list(tfidf_matrix)

def get_top_words(category, n=10):
    category_data = df[df['topic'] == category]
    tfidf_values = category_data['tfidf'].sum(axis=0)
    
    # Convert to dense array and then find indices
    tfidf_indices = tfidf_values.toarray().argsort()[0, ::-1]
    
    feature_names = vectorizer.get_feature_names_out()

    # Filter out category name, 'taylor', and 'swift'
    filtered_words = [feature_names[i] for i in tfidf_indices if feature_names[i] not in [category.lower(), 'taylor', 'swift','eras','relationship','dating','fans','8217', '8220',
    '8221', '8216']]

    # Get top 10 words (excluding 'taylor', 'swift', and category name)
    top_words = [word for word in filtered_words[:n] if word not in [category.lower(), 'taylor', 'swift']]
    
    return top_words

# Create a dictionary to store top words for each category
top_words_dict = {}

# Compute top 10 words for each category and store in the dictionary
for category in ['relationship/dating', 'tour', 'fandom', 'NFL', 'music', 'references', 'friends', 'political']:
    top_words = get_top_words(category)
    top_words_dict[category] = top_words

# Save the dictionary to a JSON file
with open('top_words_per_category.json', 'w') as json_file:
    json.dump(top_words_dict, json_file, indent=2)

print('Top words per category saved to top_words_per_category.json')
