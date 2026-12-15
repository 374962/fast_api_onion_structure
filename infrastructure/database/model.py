from sqlalchemy.orm import Mapped,mapped_column,DeclarativeBase



class Base(DeclarativeBase):
    pass


class Task_model(Base):
    __tablename__ = "tasks"

    id_task: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[int]
    pomodoro_count: Mapped[int]