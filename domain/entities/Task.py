class Task:
    
    def __init__(self,
                id_task: int | None,
                 name: str,
                 pomodoro_count: int):
        self.id_task = id_task
        self.name = name
        self.pomodoro_count = pomodoro_count


