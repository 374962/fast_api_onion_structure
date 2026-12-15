class Update_task:

    def __init__(self,repository):
        self.repository = repository


    def execute(self,id_task: int,name: str | None,pomodoro_count: int | None):
        return self.repository.update_task(id_task,name,pomodoro_count)