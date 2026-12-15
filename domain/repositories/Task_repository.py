from abc import ABC,abstractmethod

class Task_repository(ABC):





    @abstractmethod
    def get_all_tasks(self):
        pass


    @abstractmethod
    def get_task_by_id(self,id_task: int):
        pass


    @abstractmethod
    def create_task(self,name: str,pomodoro_count: int):
        pass


    @abstractmethod
    def update_task(self,id_task: int,name: str | None,pomodoro_count: int | None):
        pass


    @abstractmethod
    def delete_task(self,id_task: int):
        pass

