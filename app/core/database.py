from sqlalchemy import create_engine

from app.core.config import settings

from  sqlalchemy.orm import DeclarativeBase,sessionmaker


engine=create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
    
)


class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)
