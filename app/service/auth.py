from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.users import Users
from app.core.security import hash_password,verify_password,create_access_token,decode_access_token

    

async def register(session:AsyncSession,first_name,last_name,password,email,type):
    try:
        session.begin()
        print(password)

        
        query = await session.execute(select(Users).where(Users.email==email))
        user = query.scalar_one_or_none()

        if  user:
            raise HTTPException(
            status_code=400,
            detail="User with this email already exists ahahaha"
        )

        new_user = Users(
            first_name=first_name,
            last_name=last_name,
            email=email,
            hashed_password=str(hash_password(password)),
            type=type
        )

        session.add(new_user)
        await session.flush()
        await session.commit()

        return new_user
    
    except IntegrityError:
        await session.rollback()
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists"
        )
    
    except Exception as e:
        await session.rollback()
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
    

async def login(session:AsyncSession,email,password):
    try:
        stmt = select(Users).where(Users.email == email)
        query = await session.execute(stmt)
        user = query.scalar_one_or_none()

        if not user or not verify_password(password,user.hashed_password):
            raise HTTPException(detail="credentials incorrect",status_code=403)
        
        token = create_access_token(user.id)

        return {
            "access_token":str(token)
        }


    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
        

async def get_current_user(session:AsyncSession,token:str):
    try:
        user_id = decode_access_token(token)
        
        query = await session.execute(select(Users).where(Users.id == user_id))
        user = query.scalar_one_or_none()
        if not user:
            raise HTTPException(detail="Invalid credentials",status_code=403)
        
        return user
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
    

