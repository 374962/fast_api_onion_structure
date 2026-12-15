class Create_task:

    def __init__(self,repository):
        self.repository = repository


    def execute(self,name: str,pomodoro_count: int):
        return self.repository.create_task(name,pomodoro_count)