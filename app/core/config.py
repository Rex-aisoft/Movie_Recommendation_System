from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "app" / "models" / "artifacts"

MOVIES_CSV_PATH = DATA_DIR / "movies.csv"

TFIDF_PATH = MODEL_DIR / "tfidf.pkl"
COSINE_SIM_PATH = MODEL_DIR / "cosine_sim.pkl"
MOVIES_DF_PATH = MODEL_DIR / "movies_df.pkl"