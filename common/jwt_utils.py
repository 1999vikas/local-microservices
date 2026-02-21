from jose import JWTError,jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


security=HTTPBearer()


def verify_token(credentials:HTTPAuthorizationCredentials,settings):
    token=credentials.credentials

    try:
        payload=jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHMS]

        )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired data"
        )


