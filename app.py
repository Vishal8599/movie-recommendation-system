import streamlit as st
import pickle
import pandas as pd
import requests
import requests

def fetch_poster(movie_id):
    api_key = "YOUR_API_KEY"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        data = response.json()

        poster_path = data.get('poster_path')

        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"

    except requests.exceptions.RequestException as e:
        print("ERROR:", e)
        return "https://via.placeholder.com/500x750?text=Connection+Error"
movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
movies_dict = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

def Recommend(movie):

    movie_index = movies_dict[movies_dict['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    Recommended_movies = []
    Recommended_movies_posters = []

    for i in movies_list:
        movie_id =movies_dict.iloc[i[0]].movie_id
        Recommended_movies.append(
            movies_dict.iloc[i[0]].title
        )
        Recommended_movies_posters.append(
            fetch_poster(movie_id)
        )

    return Recommended_movies, Recommended_movies_posters


st.title("Movie Recommender System")

options = st.selectbox(
    "Select a movie:",
    movies_dict["title"].values
)

if st.button("Recommend"):

    recommended_movies, recommended_movies_posters = Recommend(options)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movies[0])
        st.image(recommended_movies_posters[0])
    with col2:
        st.text(recommended_movies[1])
        st.image(recommended_movies_posters[1])
    with col3:
        st.text(recommended_movies[2])
        st.image(recommended_movies_posters[2])
    with col4:
        st.text(recommended_movies[3])
        st.image(recommended_movies_posters[3])
    with col5:
        st.text(recommended_movies[4])
        st.image(recommended_movies_posters[4])      
    