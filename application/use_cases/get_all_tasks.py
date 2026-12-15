class Get_all_tasks:

    def __init__(self,repository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all_tasks()