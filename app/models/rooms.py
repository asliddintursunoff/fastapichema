from sqlmodel import SQLModel,Field,Relationship
from sqlalchemy import UniqueConstraint,Index
from typing import TYPE_CHECKING,List

from app.core.enums import RoomType

if TYPE_CHECKING:
    from app.models.bookings import Bookings

class Rooms(SQLModel,table = True):
    id:int = Field(primary_key=True,default=None)
    hotel_id: int = Field(foreign_key="hotels.id")

    type:RoomType
    number:int
    floor:int
    price_per_day:float
    picture:str

    __table_args__ = (
        UniqueConstraint("floor","number"),
        Index("idx_room_number","floor","number")
    )

    bookings:List["Bookings"] = Relationship(back_populates="room")
    