import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.core.config import (
    MOVIES_CSV_PATH,
    TFIDF_PATH,
    COSINE_SIM_PATH,
    MOVIES_DF_PATH
)

df = pd.read_csv(MOVIES_CSV_PATH)
df["overview"] = df["overview"].fillna("")

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["overview"])

cosine_sim = cosine_similarity(tfidf_matrix)

TFIDF_PATH.parent.mkdir(parents=True, exist_ok=True)

pickle.dump(tfidf, open(TFIDF_PATH, "wb"))
pickle.dump(cosine_sim, open(COSINE_SIM_PATH, "wb"))
pickle.dump(df, open(MOVIES_DF_PATH, "wb"))

print("✅ Training complete. Model artifacts saved.")
