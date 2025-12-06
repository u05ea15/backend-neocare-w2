from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import DATABASE_URL
print("DATABASE_URL:", DATABASE_URL)

engine = create_engine(DATABASE_URL, echo=True) #imprime todos los registros
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()