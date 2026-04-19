from sqlmodel import SQLModel,Field,Relationship
from pydantic import EmailStr

from typing import TYPE_CHECKING,List

from app.core.enums import UserType

if TYPE_CHECKING:
    from app.models.bookings import Bookings


class Users(SQLModel,table = True):
    id:int = Field(primary_key=True,default=None)
    first_name:str
    last_name:str
    email:EmailStr = Field(index=True,unique=True)
    hashed_password:str 
    type:UserType =Field(default=UserType.CLIENT)

    
    bookings:List["Bookings"] = Relationship(back_populates="user")
    