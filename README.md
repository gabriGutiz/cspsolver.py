# Classes CspSolver

Script for creating class schedules based on teacher and classroom availability.

*Just a test project - it is very slow*

## Version

Tested on python 3.13

## Expected input

A `./data` folder is expected for the input files.

In that folder must be:
- `classrooms.txt` - must have 2 columns
    - Column 0 = id (str)
    - Column 1 = name (str)
- `courses.txt` - must have 3 columns
    - Column 0 = id (str)
    - Column 1 = name (str)
    - Column 2 = work load (int)
- `teachers.txt` - must have 3 columns
    - Column 0 = id (str)
    - Column 1 = name (str)
    - Column 2 = week days (str separeted by ';')
- `times.txt` - must have 4 columns
    - Column 0 = id (str)
    - Column 1 = week day (str)
    - Column 2 = start time (str)
    - Column 3 = end time (str)

*The files must have a headers row, the first row will be ignored.*

The files inside `./data` are an example.
