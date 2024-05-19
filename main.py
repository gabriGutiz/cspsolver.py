
from cspsolver import Problem, CspSolver


def main():
    p = Problem()
    p.from_files()

    solver = CspSolver(p)
    solver.solve()


if __name__ == '__main__':
    main()

