from datetime import datetime, timedelta

from passlib.context import CryptContext

from jose import jwt,JWTError

from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


SECRET_KEY = "I love myself"
ALGORITHM = 'HS256'
EXPIRE = 60
ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password:str):
    return ctx.hash(password)

def verify_password(password:str,hashed:str)->bool:
    return ctx.verify(password,hashed)



def create_access_token(user_id):
    now = datetime.now()

    payload = {
        "sub":str(user_id),
        "exp":now+timedelta(minutes=EXPIRE),
        "type":"access"
    }

    token = jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)

    return token

def decode_access_token(token:str):
    try:
        payload = jwt.decode(token=token,algorithms=ALGORITHM,key=SECRET_KEY)

        user_id = payload.get("sub")
        if not user_id:
            raise  ValueError("Invalid token: missing subject")
        
        return int(user_id)
    except JWTError:
        raise ValueError("Invalid or expired token")
    
