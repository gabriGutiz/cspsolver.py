class Course:
    id: str
    name: str
    workload: int

    def __init__(self, id: str, name: str, workload: str):
        self.id = id
        self.name = name
        self.workload = int(workload)

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        return self.id == other.id

    def __str__(self):
        return f"Course: {self.id} | {self.name} - {self.workload}"
