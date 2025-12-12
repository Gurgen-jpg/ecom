from routers import home
from fastapi import FastAPI
from db.home import HOME_PAGE_DATA

app = FastAPI()

app.include_router(home.router)

@app.get("/")
async def get_main():
    return HOME_PAGE_DATA
