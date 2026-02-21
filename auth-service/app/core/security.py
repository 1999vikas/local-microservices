from jose import jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from app.core.config import setting

ALGORITH="HS256"

pwd_context=CryptContext(schemes=["bcrypt_sha256"],deprecated="auto")


def has_password(password:str):
    return pwd_context.hash(password)


def verify_password(password:str,hashed:str):
    return pwd_context.verify(password,hashed)

def create_token(data:dict,expires_delta:timedelta):
    to_encode=data.copy()
    expire=datetime.utcnow()+expires_delta
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,setting.SECRET_KEY,algorithm=ALGORITH)


