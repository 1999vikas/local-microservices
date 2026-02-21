from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker


DATABASE_URL="mysql+aiomysql://root:@localhost/microservice_ecom"

engine=create_async_engine(DATABASE_URL,echo=True)


AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False
)