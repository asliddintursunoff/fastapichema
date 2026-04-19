from fastapi import Body, Depends
from fastapi.params import Header
from sqlalchemy.ext.asyncio import AsyncSession


from typing import Annotated

from app.service.hotel import HotelService
from app.models.users import Users

from app.db.session import get_db
from app.service.auth import get_current_user

from app.core.security import oauth2_scheme

session = Annotated[AsyncSession,Depends(get_db)]


async def get_hotels(db:session):
    return HotelService(db)

hotel_serivce = Annotated[HotelService,Depends(get_hotels)]


async def get_current_user_dep_func(session:session,access_token=Depends(oauth2_scheme)):
    return await get_current_user(session,access_token)
current_user = Annotated[Users,Depends(get_current_user_dep_func)]