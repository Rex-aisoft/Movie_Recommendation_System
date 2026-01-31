import pickle
from app.core.config import (
    TFIDF_PATH,
    COSINE_SIM_PATH,
    MOVIES_DF_PATH
)
from app.models.recommender import MovieRecommender
from app.core.logger import logger


class InferenceService:
    """
    Handles model loading and prediction logic.
    """

    def __init__(self):
        logger.info("Loading model artifacts...")
        self.movies_df = pickle.load(open(MOVIES_DF_PATH, "rb"))
        self.cosine_sim = pickle.load(open(COSINE_SIM_PATH, "rb"))
        self.recommender = MovieRecommender(
            self.movies_df, self.cosine_sim
        )

    def recommend(self, title: str, top_n: int):
        return self.recommender.recommend(title, top_n)
