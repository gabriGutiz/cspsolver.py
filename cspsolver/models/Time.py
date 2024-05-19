
class Time:
    id: str
    week_day: str
    start_time: str
    end_time: str

    def __init__(self, id: str, week_day: str, start_time: str, end_time: str):
        self.id = id
        self.week_day = week_day
        self.start_time = start_time
        self.end_time = end_time


    def __eq__(self, other):
        is_same_class = isinstance(other, self.__class__)
        if not is_same_class:
            return False
        return self.id == other.id


    def __hash__(self):
        return hash(f'{self.id}-{self.week_day}-{self.start_time}-{self.end_time}')


    def __str__(self):
        return f'Time: {self.id} | {self.week_day} > {self.start_time} - {self.end_time}'

