from infrastructure.repository.sqlalchemy_task_repository import Sqlalchemy_task_repository
from infrastructure.database.database import session_db

def get_task_repository():
    with session_db() as session:
        yield Sqlalchemy_task_repository(session)







