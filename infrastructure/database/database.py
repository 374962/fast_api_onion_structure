from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pathlib import Path

print(Path("./database.db").resolve())


engine = create_engine("sqlite:///./database.db")

session_db = sessionmaker(engine)