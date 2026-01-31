from pydantic import BaseModel
from typing import List


class RecommendationResponse(BaseModel):
    input_movie: str
    recommendations: List[str]