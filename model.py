import pandas as pd
import ast

# Load datasets
movies = pd.read_csv("data/tmdb_5000_movies.csv")
credits = pd.read_csv("data/tmdb_5000_credits.csv")

# Merge both datasets
movies = movies.merge(credits, on="title")

# Keep only required columns
movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]

# Remove missing values
movies.dropna(inplace=True)

# Function to extract names from JSON columns
def convert(text):
    result = []
    for i in ast.literal_eval(text):
        result.append(i['name'])
    return result

# Function to get top 3 cast members
def convert_cast(text):
    result = []
    count = 0
    for i in ast.literal_eval(text):
        if count < 3:
            result.append(i['name'])
            count += 1
        else:
            break
    return result

# Function to get director name
def fetch_director(text):
    result = []
    for i in ast.literal_eval(text):
        if i['job'] == 'Director':
            result.append(i['name'])
    return result

# Apply functions
movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
movies['cast'] = movies['cast'].apply(convert_cast)
movies['crew'] = movies['crew'].apply(fetch_director)

# Convert overview into list
movies['overview'] = movies['overview'].apply(lambda x: x.split())

print(movies.head())
# Remove spaces from words
def collapse(L):
    return [i.replace(" ", "") for i in L]

movies['genres'] = movies['genres'].apply(collapse)
movies['keywords'] = movies['keywords'].apply(collapse)
movies['cast'] = movies['cast'].apply(collapse)
movies['crew'] = movies['crew'].apply(collapse)

# Create tags
movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']

# New DataFrame
new_df = movies[['movie_id', 'title', 'tags']]

# Convert list to string
new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x))

# Convert to lowercase
new_df['tags'] = new_df['tags'].apply(lambda x: x.lower())

print(new_df.head())
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# Convert text into vectors
cv = CountVectorizer(max_features=5000, stop_words='english')

vectors = cv.fit_transform(new_df['tags']).toarray()

# Calculate similarity
similarity = cosine_similarity(vectors)

print("Similarity Matrix Shape:", similarity.shape)

# Save model files
pickle.dump(new_df, open("models/movies.pkl", "wb"))
pickle.dump(similarity, open("models/similarity.pkl", "wb"))

print("Recommendation Model Created Successfully!")