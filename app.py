import os
import streamlit as st
import pickle
import pandas as pd
import numpy as np
import requests
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("OMDB_API_KEY")
#st.set_page_config(
#    page_title="Movie Recommendation System",
#    page_icon="🎬",
#   layout="wide"
#)
st.markdown("""
<style>

img{
transition:0.3s;
border-radius:10px;
}

img:hover{
transform:scale(1.05);
}

</style>
""",unsafe_allow_html=True)

movies_list=pickle.load(open('movie_dict.pkl','rb'))
movies_list=pd.DataFrame(movies_list)
movies=movies_list['title'].values
similarity = np.load('similarity.npy')

def fetch_poster(movie_name):
    url=f"https://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
    response=requests.get(url)
    data=response.json()

    if data['Response']=='True':
        return data['Poster']
    else:
        return None
def fetch_movie(movie_name):
    url=f"https://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
    response=requests.get(url)
    return response.json()

def recommend(movie):
    movie_data=movies_list[movies_list['title'].str.lower()==movie.lower()]
    if movie_data.empty:
        st.error("Movie not found in dataset")
        return
    movie_idx=movies_list[movies_list['title'].str.lower()==movie.lower()].index[0]
    distances=similarity[movie_idx]
    movie_indices=sorted(list(enumerate(distances)),key=lambda x:x[1],reverse=True)[1:6]
    recommended_movies=[]
    movies_poster=[]
    for i in movie_indices:
        movie_id = i[0]
        # fetch posters from API
        movies_poster.append(fetch_poster(movies[movie_id]))
        recommended_movies.append(movies_list.iloc[i[0]].title)
    return recommended_movies,movies_poster

st.title("🎬 Movie Recommendation System")
st.markdown("""Discover Movies similar to your favourite Movies!""")
st.divider()

selected_movie_name=st.selectbox("select a movie",movies)
Movie=fetch_movie(selected_movie_name)

col1, col2 = st.columns([1, 2])#[1,2] mean 1/3 part for poster and 2/3 part for information

with col1:
    st.image(Movie["Poster"], width=250)

with col2:
    st.subheader(Movie["Title"])
    st.write("⭐ Rating:", Movie["imdbRating"])
    st.write("📅 Year:", Movie["Year"])
    st.write("🎭 Genre:", Movie["Genre"])
    st.write(Movie["Plot"])

st.divider()


if st.button("Recommend Movies"):
    with st.spinner("🔍 Finding similar movies..."):
        recommendations, posters = recommend(selected_movie_name)
        cols = st.columns(5)
        for col, movie, poster in zip(cols, recommendations, posters):
            with col:
                with st.container():
                    if poster:
                        st.image(poster)
                    else:
                        st.write("No Poster")
                    info = fetch_movie(movie)
                    st.markdown(f"**{movie}**")
                    st.caption(f"📅 Year: {info['Year']}")
                    st.caption(f"⭐{info['imdbRating']}")
                    st.caption(f"🎭 Genre: {info['Genre']}")
                    st.caption(info["Plot"])
#{"Title":"Batman Begins","Year":"2005","Rated":"PG-13","Released":"15 Jun 2005","Runtime":"140 min","Genre":"Action, Crime, Drama","Director":"Christopher Nolan","Writer":"Bob Kane, David S. Goyer, Christopher Nolan","Actors":"Christian Bale, Michael Caine, Ken Watanabe","Plot":"After witnessing his parents' death, billionaire Bruce Wayne learns the art of fighting to confront injustice. When he returns to Gotham as Batman, he must stop a secret society that intends to destroy the city.","Language":"English, Mandarin","Country":"United States, United Kingdom","Awards":"Nominated for 1 Oscar. 15 wins & 79 nominations total","Poster":"https://m.media-amazon.com/images/M/MV5BMzA2NDQzZDEtNDU5Ni00YTlkLTg2OWEtYmQwM2Y1YTBjMjFjXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg","Ratings":[{"Source":"Internet Movie Database","Value":"8.2/10"},{"Source":"Rotten Tomatoes","Value":"85%"},{"Source":"Metacritic","Value":"70/100"}],"Metascore":"70","imdbRating":"8.2","imdbVotes":"1,709,629","imdbID":"tt0372784","Type":"movie","DVD":"N/A","BoxOffice":"$206,863,479","Production":"N/A","Website":"N/A","Response":"True"}