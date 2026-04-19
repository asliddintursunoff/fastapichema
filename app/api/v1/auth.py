from fastapi import APIRouter

from typing import List

from fastapi.params import Depends

from app.schemas.users import UserRegister,UserRead,LoginUser
from app.schemas.auth import TokenRead

from app.api.deps import  current_user,session
from app.service.auth import login,register


from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    tags=["Auth"],
    prefix="/auth"
)


@router.post("/register",response_model=UserRead)
async def register_user(data:UserRegister,session:session):  
    return await register(session,**data.model_dump(exclude={"password_check"}))


@router.post("/login",response_model=TokenRead)
async def login_user(session:session,data:OAuth2PasswordRequestForm = Depends(),):  
    return await login(session,data.username,data.password)

@router.get('/me',response_model=UserRead)
async def me(current_user:current_user):
    return  current_user