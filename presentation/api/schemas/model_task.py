from pydantic import BaseModel


class Task_pydantic(BaseModel):
    id_task: int
    name: str
    pomodoro_count: int





