from pydantic import BaseModel


class Task_pydantic(BaseModel):
    id_task: int
    name: str
    pomodoro_count: int



class Get_task_by_id(BaseModel):
    id_task: int


class Patch_task(BaseModel):
    id_task: int
    name: str | None
    pomodoro_count: int | None


class Create_task(BaseModel):
    name: str
    pomodoro_count: int


class Delete_task(BaseModel):
    id_task: int


