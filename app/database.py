import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

url = os.getenv('url')


if url is None:
    raise ValueError

engine = create_engine(url)

with engine.connect() as connetion:
    url= url,
    echo=False,
    autocommit=False,


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
session = SessionLocal()

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

