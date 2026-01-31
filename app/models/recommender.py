import pandas as pd
import pickle
from app.core.logger import logger

class MovieRecommender:
    """
    Content-based movie recommender using cosine similarity.
    """

    def __init__(self, movies_df, cosine_sim):
        self.movies = movies_df
        self.cosine_sim = cosine_sim
        self.indices = pd.Series(
            self.movies.index,
            index=self.movies["title"]
        ).drop_duplicates()

        logger.info("MovieRecommender initialized successfully")

    def recommend(self, title: str, top_n: int = 5):
        title_lower = title.lower()
        matches = self.indices[self.indices.index.str.lower() == title_lower]

        if matches.empty:
            return []

        idx = matches.iloc[0]

        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1: top_n + 1]

        movie_indices = [i[0] for i in sim_scores]
        return self.movies["title"].iloc[movie_indices].tolist()
