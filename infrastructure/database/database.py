from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_PATH



engine = create_engine(DATABASE_PATH)

session_db = sessionmaker(engine)