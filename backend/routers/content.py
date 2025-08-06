from fastapi import APIRouter
from services.personalization import recommend_content

router = APIRouter()

@router.get("/recommended/{user_id}")  # Fix: '@router.grt' → '@router.get', also corrected route path
def get_recommendation(user_id: str):
    return recommend_content(user_id)
