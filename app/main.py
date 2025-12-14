from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.core.database import init_db
from app.routes.page_routes import router as page_router
from app.routes.post_routes import router as post_router

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
def root():
    return {"message": "Service is running"}

app.include_router(page_router)
app.include_router(post_router)
