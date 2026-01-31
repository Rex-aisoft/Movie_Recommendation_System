from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Movie Recommendation API",
    version="1.0",
    description="Content-Based Movie Recommendation System"
)

app.include_router(router)


@app.get("/")
def root():
    return {"status": "API is running"}
