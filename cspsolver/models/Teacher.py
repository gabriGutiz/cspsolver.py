
class Teacher:
    id: str
    name: str
    week_days: list[str]

    def __init__(self, id: str, name: str, week_days: str):
        self.id = id
        self.name = name
        self.week_days = self._week_days_from_string(week_days)


    def __eq__(self, other):
        is_same_class = isinstance(other, self.__class__)
        if not is_same_class:
            return False
        return self.id == other.id


    @staticmethod
    def _week_days_from_string(col: str, delimiter: str = ';') -> list[str]:
        wds = col.split(delimiter)

        if not wds:
            return []

        return [wd.strip() for wd in wds]


    def __str__(self):
        return f'Teacher: {self.id} | {self.name} - {self.week_days}'

