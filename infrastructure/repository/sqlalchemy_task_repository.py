from sqlalchemy import select,delete,update,insert
from domain.repositories.Task_repository import Task_repository
from domain.entities.Task import Task
from infrastructure.database.model import Task_model


class Sqlalchemy_task_repository(Task_repository):

    def __init__(self,session):
        self.session = session



    def get_all_tasks(self) -> list[Task]:
        req = select(Task_model)

        tasks = self.session.execute(req).scalars().all()

        return [
            Task(
                id_task = task.id_task,
                name = task.name,
                pomodoro_count = task.pomodoro_count
            )
            for task in tasks
        ]



    def get_task_by_id(self,id_task: int) -> Task:
        req = select(Task_model).where(Task_model.id_task == id_task)

        tasks = self.session.execute(req).scalar_one_or_none()

        if tasks is None:
            return None

        return Task(id_task = tasks.id_task,
                    name = tasks.name,
                    pomodoro_count = tasks.pomodoro_count)



    def create_task(self,name: str,pomodoro_count: int):
        req = insert(Task_model).values(name = name,pomodoro_count = pomodoro_count).returning(Task_model.id_task)

        inserts_id = self.session.execute(req).scalar_one()

        self.session.commit()

        return self.get_task_by_id(inserts_id)



    def patch_task(self,id_task: int,name: str | None,pomodoro_count: int | None) -> Task | None:
        t_old = self.get_task_by_id(id_task)

        if t_old is None:
            return None
        
        t = Task_model()
        t.id_task = id_task
        if name is None:
            t.name = t_old.name
        else: 
            t.name = name

        if pomodoro_count is None:
            t.pomodoro_count = t_old.pomodoro_count
        else: 
            t.pomodoro_count = pomodoro_count

        req = update(Task_model).where(Task_model.id_task == id_task).values(name = t.name,pomodoro_count = t.pomodoro_count)

        self.session.execute(req)

        self.session.commit()

        return Task(
            id_task = t.id_task,
            name = t.name,
            pomodoro_count = t.pomodoro_count
        )

        


    def delete_task(self,id_task: int) -> Task | None:
        deleted_task = self.get_task_by_id(id_task)
        if deleted_task is None:
            return None

        req = delete(Task_model).where(Task_model.id_task == id_task)

        self.session.execute(req)

        self.session.commit()

        return deleted_task

        

        
