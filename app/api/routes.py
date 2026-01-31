from fastapi import APIRouter, Query
from app.services.inference import InferenceService
from app.api.schemas import RecommendationResponse

router = APIRouter()
inference_service = InferenceService()


@router.get("/recommend", response_model=RecommendationResponse)
def recommend_movie(
    title: str = Query(..., description="Movie title"),
    top_n: int = Query(5, ge=1, le=20)
):
    recommendations = inference_service.recommend(title, top_n)
    return {
        "input_movie": title,
        "recommendations": recommendations
    }
