
class Classroom:
    id: str
    name: str
    
    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name


class Course:
    id: str
    name: str
    workload: int

    def __init__(self, id: str, name: str, workload: str):
        self.id = id
        self.name = name
        self.workload = int(workload)


class Teacher:
    id: str
    name: str
    week_days: list[str]

    def __init__(self, id: str, name: str, week_days: str):
        self.id = id
        self.name = name
        self.week_days = self._week_days_from_string(week_days)


    @staticmethod
    def _week_days_from_string(col: str, delimiter: str = ';') -> list[str]:
        wds = col.split(delimiter)

        if not wds:
            return []

        return [wd.strip() for wd in wds]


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

