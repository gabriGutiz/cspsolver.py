from cspsolver.models import Time, Classroom, Teacher, Course


class TimeState:
    time: Time
    classroom: Classroom
    course: Course
    teacher: Teacher

    def __init__(self,
                 time: Time,
                 classroom: Classroom,
                 course: Course,
                 teacher: Teacher
                 ):

        self.time = time
        self.classroom = classroom
        self.course = course
        self.teacher = teacher


    def __str__(self):
        return f'State: {self.time} || {self.classroom} || {self.course} || {self.teacher}'
    

    __repr__ = __str__

