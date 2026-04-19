from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.hotels import Hotels


class HotelService:
    def __init__(self,session:AsyncSession):
        self.session = session

    async def create_hotel(self,name:str,location:str,description:str):
        try:
            async with self.session.begin():
                hotel = Hotels(name=name,description=description,location=location)
                self.session.add(hotel)
                await self.session.flush()


            return hotel
            
        except Exception as e:
            raise HTTPException(detail=str(e),status_code=500)
        
    async def get_all(self):
        try:
            stmt = select(Hotels)
            query = await self.session.execute(stmt)
            return query.scalars().all()
        except Exception as e:
            raise HTTPException(detail=str(e),status_code=500)
        
    async def get_by_id(self,id:int):
        try:
            stmt = select(Hotels).where(Hotels.id==id)
            query = await self.session.execute(stmt)
            hotel = query.scalar_one_or_none()
            if not hotel:
                raise HTTPException(detail="Hotel with id:"+id+" is not found!",status_code=404)
            return hotel
        except Exception as e:
            raise HTTPException(detail=str(e),status_code=500)
        