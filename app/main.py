from fastapi import FastAPI

from app.db.session import create_db_tables
from app.api.routers import master_router


async def life_cycle(app:FastAPI):
    yield await create_db_tables()


app = FastAPI(
    version="1.0",
    title="Hotel Booking System",
    lifespan=life_cycle
)

app.include_router(master_router)



