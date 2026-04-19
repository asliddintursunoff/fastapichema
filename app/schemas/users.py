from fastapi import HTTPException
from pydantic import BaseModel,EmailStr, Field,model_validator

from app.core.enums import UserType

class UserBase(BaseModel):
    first_name:str
    last_name:str
    email:EmailStr 
    
    type:UserType

    

class UserRegister(UserBase):
    password:str  = Field(min_length=8)
    password_check:str = Field(min_length=8)


    @model_validator(mode='after')
    def validate_password(self):
        if self.password != self.password_check:
            raise ValueError("Passwords do not match")
        
        return self
    
class LoginUser(BaseModel):
    email:str
    password:str = Field(min_length=8)
    
class UserRead(UserBase):
    id:int