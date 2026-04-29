from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_diff():
    return {"status": "ok"}
