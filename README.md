# Study Planner
Video Demo: https://youtu.be/vDnwFDhAjOY

## Description
Study Planner is an offline command-line application for tracking study tasks. It is designed for a student who wants a simple list without an account, web service, or database server. The program can add a task with an optional due date, list tasks, mark a task as done, delete a task, and quit. A task is shown as open, overdue, or done. This makes it possible to see what still needs attention and whether its due date has passed.

## Running and using the planner
Run `python project.py` from the project directory. The menu offers five numbered choices. Choose 2 to add a task, supply a non-empty title, and optionally enter a date such as 2026-12-30. Press Enter at the date prompt to leave the date unset. Choose 1 to list tasks; each row shows its number, title, due date or lack of a date, and status. Choose 3 and enter a displayed number to mark that task done. Choose 4 and enter its number to delete it. Choose 5 to exit.

## Data and validation
The program stores tasks in `study_tasks.json` beside `project.py`. Each task is a dictionary with a title, an optional due date, and a Boolean completion flag. The list is loaded when the program starts and written after a task is added, marked done, or deleted. If the file does not exist, the planner begins with an empty list. Keeping the file beside the program makes the data location predictable even when the command is launched from another directory. JSON was chosen because it is readable and needs only the Python standard library.

Titles are normalized by removing leading and trailing whitespace and collapsing runs of whitespace between words. An empty title raises a ValueError rather than creating an unusable task. The date parser accepts a blank value as no deadline and otherwise uses Python's date parser to validate and normalize the date. A malformed date is reported to the user. When a task is complete, its status is done regardless of its deadline. Otherwise, a date before today is overdue; a date equal to today, a later date, or no date is open. Task numbers are checked before updates so zero, negative, and out-of-range choices do not select a different item.

## Structure and tests
`project.py` contains the menu in `main` and separates the core rules into small top-level functions. `clean_title` checks and normalizes a title, `parse_due` handles optional dates, `make_task` constructs a new task, and `task_status` determines its state. `load_tasks` and `save_tasks` handle persistence. The separation makes the rules independently testable without entering commands at the menu. The main guard prevents the interactive loop from starting when the module is imported by the tests.

`requirements.txt` lists pytest as the only test dependency. To install it, run `python -m pip install -r requirements.txt` from the project directory.

`test_project.py` uses pytest to exercise title cleanup and rejection, optional and invalid dates, task creation, and status calculation with a fixed date. With pytest available, run `python -m pytest test_project.py` from the project directory. A fixed date keeps the overdue test independent of the day the tests run. The application itself requires only Python's standard library; pytest is needed for the test suite, not for ordinary use. The menu and local file format are deliberately simple. They are suitable for a personal list, but do not provide synchronization between devices, multiple users, reminders, or recovery of a deleted task.