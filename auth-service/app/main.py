from fastapi import FastAPI,Depends,HTTPException
from contextlib import asynccontextmanager
from app.database import engine,AsyncSessionLocal
from app.models.User import Base, User
from app.schemas.user import UserLogin,UserCreate
from sqlalchemy import select
from app.core.security import verify_password,create_token,has_password
from datetime import timedelta



@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    




async def get_db():
    async with AsyncSessionLocal() as session:
        yield session



app=FastAPI(lifespan=lifespan)

# Login route
@app.post('/login')
async def login(data:UserLogin, db=Depends(get_db)):

    result = await db.execute(select(User).where(User.username == data.username))
    user = result.scalar_one_or_none()

    if not user:
       raise HTTPException(status_code=404, detail="User Not Exists !")

    if not verify_password(data.password,user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token=create_token({"sub": user.username},timedelta(minutes=20))
    return  {"token":token}


# register route
@app.post('/register')
async def register(user:UserCreate,db=Depends(get_db)):
    
    user=User(
        username=user.username,
        hashed_password=has_password(user.password)
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
    







