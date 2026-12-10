from collections.abc import Iterator
from copy import copy

from cspsolver import Problem

from ._TimeState import TimeState
from ._utils import has_duplicates


class CspSolver:
    def __init__(self, problem: Problem):
        self.problem = problem
        self.workload_per_time = 2

    def _have_solution(self) -> bool:
        total_workload = sum([c.workload for c in self.problem.courses])  # per week
        total_classes = len(self.problem.times) * len(self.problem.classrooms)
        return total_classes * self.workload_per_time >= total_workload

    def _calculate_heuristic(
        self, state: list[TimeState], current_st: list[TimeState]
    ) -> float:
        # returns the heuristic of the passed state
        return 0.0

    def _get_possible_choices(
        self, state: list[TimeState]
    ) -> Iterator[list[TimeState]]:
        # returns possible choices to state
        for i in range(len(state)):
            if not state[i].course:
                for c in self.problem.courses:
                    states_copy = copy(state)
                    nstate = copy(state[i])
                    nstate.course = c

                    states_copy[i] = nstate
                    yield states_copy

            if not state[i].teacher:
                for t in self.problem.teachers:
                    states_copy = copy(state)
                    nstate = copy(state[i])
                    nstate.teacher = t

                    states_copy[i] = nstate
                    yield states_copy

    def _is_valid_choice(self, state: list[TimeState]) -> bool:
        # check if state breaks any constraint

        # check if any teacher is in more than one class at the same time
        for teacher in self.problem.teachers:
            times_of_teacher = [s for s in state if s.teacher == teacher]

            if has_duplicates(times_of_teacher, lambda t: t.time):
                return False

            # check if any teacher is in any class of that the time is not avaiable
            for t in times_of_teacher:
                if t.time.week_day not in teacher.week_days:
                    return False

        # check if any classroom is used for more than one course at the same time
        for classroom in self.problem.classrooms:
            times_of_class = [s for s in state if s.classroom == classroom]

            if has_duplicates(times_of_class, lambda t: t.time):
                return False

        # check if any course is teached at the same time of any other
        for course in self.problem.courses:
            times_of_courses = [s for s in state if s.course == course]

            if has_duplicates(times_of_courses, lambda t: t.time):
                return False

        return True

    def _is_solved(self, state: list[TimeState]) -> bool:
        # check if all constraint are satisfied and all courses are allocated
        if not self._is_valid_choice(state):
            return False

        # check if all times with course have teacher and vice-versa
        for s in state:
            if (s.course and not s.teacher) or (s.teacher and not s.course):
                return False

        # check if all courses respect its workload
        for c in self.problem.courses:
            course_workload = (
                sum([1 for v in state if v.course == c]) * self.workload_per_time
            )

            if course_workload < c.workload:
                return False

        return True

    def _backtracking(self, state: list[TimeState]) -> list[TimeState]:
        if self._is_solved(state):
            return state

        for s in self._get_possible_choices(state):
            if not self._is_valid_choice(s):
                continue

            result = self._backtracking(s)

            if result:
                return result
        return []

    def _print_result(self, state: list[TimeState]):
        week_days = list(set([t.week_day for t in self.problem.times]))
        week_days = sorted(
            week_days,
            key=lambda x: [t.id for t in self.problem.times if t.week_day == x][0],
        )

        max_classroom_name = max([len(c.name) for c in self.problem.classrooms])
        max_course_name = max([len(c.name) for c in self.problem.courses])

        for wd in week_days:
            print("=" * 30, wd, "=" * 30)

            vars = [var for var in state if var.time.week_day == wd]
            vars = sorted(vars, key=lambda s: s.time.id)
            for v in vars:
                if not v.time or not v.teacher or not v.course:
                    continue
                classroom_name = v.classroom.name + " " * (
                    max_classroom_name - len(v.classroom.name)
                )
                course_name = v.course.name + " " * (
                    max_course_name - len(v.course.name)
                )
                print(
                    f"{v.time.start_time} - {v.time.end_time} | {classroom_name} | {course_name} | {v.teacher.name}"
                )

    def solve(self):
        if not self._have_solution():
            print("Problem with no solution")
            return

        state = []
        for t in self.problem.times:
            for c in self.problem.classrooms:
                state.append(TimeState(t, c, None, None))

        # call backtracking
        solution = self._backtracking(state)
        if solution:
            self._print_result(solution)
        else:
            print("Problem with no solution")
