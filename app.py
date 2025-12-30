import pickle
import pandas as pd
import streamlit as st
import requests

# -------------------------------
# CONFIG
# -------------------------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# -------------------------------
# LOAD DATA
# -------------------------------
movies_dict = pickle.load(open("movies.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

# -------------------------------
# TMDB API CONFIG
# -------------------------------
API_KEY=""#your api

def fetch_poster(movie_title):
    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={API_KEY}&query={movie_title}"
    )
    response = requests.get(url)
    data = response.json()

    if data.get("results"):
        poster_path = data["results"][0].get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
    return None

# -------------------------------
# RECOMMENDATION FUNCTION
# -------------------------------
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:
        title = movies.iloc[i[0]].title
        recommended_movies.append(title)
        recommended_posters.append(fetch_poster(title))

    return recommended_movies, recommended_posters

# -------------------------------
# UI
# -------------------------------
st.title("🎬 Movie Recommender System")
st.write("Find movies similar to your favorite ones 🍿")

selected_movie = st.selectbox(
    "Type or select a movie from the list",
    movies["title"].values
)

if st.button("🚀 Recommend"):
    with st.spinner("Finding great movies for you..."):
        names, posters = recommend(selected_movie)

    st.subheader("🍿 Recommended Movies")

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            if posters[i]:
                st.image(posters[i], use_container_width=True)
            else:
                st.image(
                    "https://via.placeholder.com/300x450?text=No+Poster",
                    use_container_width=True
                )
            st.caption(names[i])
