import streamlit as st
import requests

API_URL = "http://localhost:8000/recommend"

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")

st.title("🎬 Movie Recommendation System")
st.write("Discover similar movies instantly.")

movie = st.text_input("Enter movie title")
top_n = st.slider("Number of recommendations", 1, 20, 5)

if st.button("Recommend"):
    if movie.strip():
        with st.spinner("Fetching recommendations..."):
            response = requests.get(API_URL, params={"title": movie, "top_n": top_n})
            if response.status_code == 200:
                for i, rec in enumerate(response.json()["recommendations"], 1):
                    st.write(f"{i}. {rec}")
            else:
                st.error("API error")
    else:
        st.warning("Please enter a movie title")
