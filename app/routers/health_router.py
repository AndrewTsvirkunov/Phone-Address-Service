from fastapi import APIRouter


router = APIRouter(tags=["health"])


@router.get("/", summary="Health check")
async def health_check():
    """
    Простой healthcheck эндпоинт.
    """
    return {"status": "ok"}