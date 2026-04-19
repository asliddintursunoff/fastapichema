from fastapi import APIRouter

from typing import List

from app.api.deps import hotel_serivce
from app.schemas.hotels import HotelRead,HotelBase
router = APIRouter(
    tags=["Hotel"],
    prefix="/hotels"
)

@router.get("/",response_model=List[HotelRead])
async def get_hotels(service:hotel_serivce):
    return await service.get_all()




@router.post("/",response_model=HotelRead)
async def create_hotels(service:hotel_serivce,data:HotelBase):
    return await service.create_hotel(**data.model_dump())

