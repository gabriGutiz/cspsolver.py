import os

from CspSolver.exceptions import *
from CspSolver.models import Course, Teacher, Time, Classroom
from ._utils import process_file


class Problem:
    def __init__(self):
        self.courses: list[Course] = []
        self.teachers: list[Teacher] = []
        self.times: list[Time] = []
        self.classrooms: list[Classroom] = []


    def from_files(
        self,
        folder: str = 'data',
        courses_file: str = 'courses.txt',
        teachers_file: str = 'teachers.txt',
        classrooms_file: str = 'classrooms.txt',
        times_file: str = 'times.txt'
        ) -> None:

        if not os.path.exists(folder):
            raise InvalidInputException(f'Folder \'{folder}\' does not exists')

        files = os.listdir(folder)
        if not files:
            raise InvalidInputException(f'Folder \'{folder}\' is empty')

        for file in files:
            if file == courses_file:
                self._process_courses_file(os.path.join(folder, file))
            elif file == teachers_file:
                self._process_teachers_file(os.path.join(folder, file))
            elif file == classrooms_file:
                self._process_classrooms_file(os.path.join(folder, file))
            elif file == times_file:
                self._process_times_file(os.path.join(folder, file))

            continue


    def _process_courses_file(
        self,
        path: str,
        header_row: bool = True,
        delimiter: str = ','
        ) -> None:

        def read_line(cols: list[str]) -> Course:
            return Course(cols[0], cols[1], cols[2])

        self.courses = process_file(path, 3, read_line, header_row, delimiter)


    def _process_teachers_file(
        self,
        path: str,
        header_row: bool = True,
        delimiter: str = ','
        ) -> None:

        def read_line(cols: list[str]) -> Teacher:
            return Teacher(cols[0], cols[1], cols[2])

        self.teachers = process_file(path, 3, read_line, header_row, delimiter)


    def _process_classrooms_file(
        self,
        path: str,
        header_row: bool = True,
        delimiter: str = ','
        ) -> None:

        def read_line(cols: list[str]) -> Classroom:
            return Classroom(cols[0], cols[1])

        self.classrooms = process_file(path, 2, read_line, header_row, delimiter)


    def _process_times_file(
        self,
        path: str,
        header_row: bool = True,
        delimiter: str = ','
        ) -> None:

        def read_line(cols: list[str]) -> Time:
            return Time(cols[0], cols[1], cols[2], cols[3])

        self.times = process_file(path, 4, read_line, header_row, delimiter)

