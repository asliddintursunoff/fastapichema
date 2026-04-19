from sqlmodel import SQLModel,Field

class Hotels(SQLModel,table = True):
    id:int = Field(primary_key=True,default=None)
    name:str
    location :str
    description:str|None = None