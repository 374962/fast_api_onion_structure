from fastapi import APIRouter,Depends
from application.use_cases import Get_task_by_id,Get_all_tasks,Create_task,Patch_task,Delete_task
from domain.entities.Task import Task
from fastapi import HTTPException
from infrastructure.dependencies import get_task_repository



router = APIRouter(prefix = "/tasks")


@router.get("/",response_model = list[Task])
def get_all_tasks(repository = Depends(get_task_repository)):
    use_cases = Get_all_tasks(repository)

    tasks = use_cases.execute()

    return tasks


@router.get("/{id_task}",response_model = Task)
def get_task_by_id(id_task: int,repository = Depends(get_task_repository)):
    
    use_cases = Get_task_by_id(repository)
    
    tasks = use_cases.execute(id_task)

    if tasks is None:
        raise HTTPException(status_code = 404,detail = "не найдено")
    
    return tasks


@router.post("/",response_model = Task)
def create_task(name: str,pomodoro_count: int,repository = Depends(get_task_repository)):

    use_cases = Create_task(repository)
        
    tasks = use_cases.execute(name,pomodoro_count)

    if tasks is None:
        raise HTTPException(status_code = 500,detail = "ошибка создания")

    return tasks



@router.patch("/{id_task}",response_model = Task)
def patch_task(id_task: int,name: str | None,pomodoro_count: int | None,repository = Depends(get_task_repository)):

    use_cases = Patch_task(repository)

    tasks = use_cases.execute(id_task,name,pomodoro_count)

    if tasks is None:
        raise HTTPException(status_code = 404,detail = "задача не найдена")

    return tasks



@router.delete("/{id_task}",response_model = Task)
def delete_task(id_task: int,repository = Depends(get_task_repository)):

    use_cases = Delete_task(repository)

    tasks = use_cases.execute(id_task)

    if tasks is None:
        raise HTTPException(status_code = 404,detail = "задача не найдена")

    return tasks


    





