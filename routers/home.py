from fastapi import APIRouter

from db.home import HOME_PAGE_DATA


router = APIRouter(prefix="/api")

@router.get("/home")
async def get_home_page(): 
    return HOME_PAGE_DATA