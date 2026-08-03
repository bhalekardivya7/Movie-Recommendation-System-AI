from flask import Flask, render_template, request
import pickle
import requests
from config import API_KEY
from pymongo import MongoClient

app = Flask(__name__)


client = MongoClient("mongodb://localhost:27017/")
db = client["movie_db"]

favorites = db["favorites"]
print("MongoDB Connected Successfully")

# Load recommendation model
movies = pickle.load(open("models/movies.pkl", "rb"))
similarity = pickle.load(open("models/similarity.pkl", "rb"))

# Paste your OMDb API Key here


def fetch_movie_details(movie_name):
    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={movie_name}"
    response = requests.get(url)
    data = response.json()

    if data.get("Response") == "True":
        return {
            "title": data.get("Title"),
            "poster": data.get("Poster"),
            "year": data.get("Year"),
            "rating": data.get("imdbRating"),
            "genre": data.get("Genre"),
            "director": data.get("Director"),
            "actors": data.get("Actors"),
            "plot": data.get("Plot"),
            "trailer": f"https://www.youtube.com/results?search_query={movie_name}+Official+Trailer"
        }

    return {
        "title": movie_name,
        "poster": "https://via.placeholder.com/300x450?text=No+Poster",
        "year": "N/A",
        "rating": "N/A",
        "genre": "N/A",
        "director": "N/A",
        "actors": "N/A",
        "plot": "Movie details not found.",
        "trailer": f"https://www.youtube.com/results?search_query={movie_name}+Official+Trailer"
    }


def recommend(movie):
    movie = movie.lower()

    movie_data = movies[movies["title"].str.lower() == movie]

    if movie_data.empty:
        return []

    index = movie_data.index[0]

    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:11]

    recommendations = []

    for i in movie_list:
        movie_name = movies.iloc[i[0]].title
        recommendations.append(fetch_movie_details(movie_name))

    return recommendations

@app.route("/suggest")
def suggest():

    query = request.args.get("q", "").lower()

    suggestions = []

    if query:

        matches = movies[
            movies['title'].str.lower().str.contains(query)
        ]

        suggestions = matches['title'].head(5).tolist()

    return {"suggestions": suggestions}

@app.route("/favorite", methods=["POST"])
def favorite():
    movie = request.form["movie"]

    result = favorites.insert_one({
        "movie": movie
    })

    print(result.inserted_id)

    return "Movie Added to Favorites ❤️"
@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []
    error = ""

    if request.method == "POST":

        movie = request.form["movie"]

        recommendations = recommend(movie)

        if len(recommendations) == 0:
            error = "Movie not found!"

    return render_template(
        "index.html",
        recommendations=recommendations,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)