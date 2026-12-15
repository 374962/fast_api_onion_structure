class Delete_task():

    def __init__(self,repository):
        self.repository = repository


    def execute(self,id_task: int):
        return self.repository.delete_task(id_task)