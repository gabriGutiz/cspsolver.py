
class Classroom:
    id: str
    name: str
    
    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name


    def __eq__(self, other):
        is_same_class = isinstance(other, self.__class__)
        if not is_same_class:
            return False
        return self.id == other.id


    def __str__(self):
        return f'Class: {self.id} | {self.name}'

