from sqlmodel import SQLModel,Field,Relationship,CheckConstraint
from typing import TYPE_CHECKING

from datetime import date


from app.core.enums import StatusType
if TYPE_CHECKING:
    from app.models.rooms import Rooms
    from app.models.users import Users
   

class Bookings(SQLModel,table = True):
    id:int = Field(primary_key=True,default=None)
    user_id:int = Field(foreign_key="users.id",ondelete="CASCADE",nullable=False)
    room_id:int = Field(foreign_key="rooms.id",ondelete="CASCADE",nullable=False)
    date_from: date= Field(nullable=False)
    date_to:date = Field(nullable=False)
    status:StatusType = Field(default=StatusType.PENDING)
    user:"Users" = Relationship(back_populates="bookings")
    room:"Rooms" = Relationship(back_populates="bookings")

    __table_args__ = (
        CheckConstraint("date_to>date_from",name="check_dates"),
    )


