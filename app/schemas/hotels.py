from pydantic import BaseModel

class HotelBase(BaseModel):
    name:str
    location :str
    description:str|None

class HotelRead(HotelBase):
    id:int


