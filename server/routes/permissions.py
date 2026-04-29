from fastapi import APIRouter

router = APIRouter()

@router.get("/check")
async def check_permissions():
    return {"status": "ok"}
