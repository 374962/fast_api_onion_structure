class Get_task_by_id:

    def __init__(self,repository):
        self.repository = repository


    def execute(self,id_task: int):
        return self.repository.get_task_by_id(id_task)