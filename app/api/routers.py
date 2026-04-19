from fastapi import APIRouter

from app.api.v1 import (
    hotels,
    auth
)
master_router = APIRouter()

master_router.include_router(hotels.router)
master_router.include_router(auth.router)