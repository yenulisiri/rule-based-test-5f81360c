# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall allow users to create new tasks.",
      "The system shall allow users to create a new subtask for a selected task.",
      "The system shall allow users to edit an existing task, including its name, color, description, priority, due date, completion status, timer, payment details, and notes.",
      "The system shall allow users to move a task or subtask between categories or parent tasks.",
      "The system shall allow users to delete a selected task or subtask, along with any nested subtasks.",
      "The system shall allow users to mark a selected task as completed.",
      "The system shall allow users to mark a selected task as uncompleted.",
      "The system shall allow users to start a timer for a selected task.",
      "The system shall allow users to pause the timer for a selected task.",
      "The system shall allow users to edit the payment details for a selected task, including payment per hour, payment for completion, paid status, terms, and payment notes.",
      "The system shall allow users to create a new note for a selected task.",
      "The system shall allow users to view all notes associated with a selected task.",
      "The system shall allow users to delete an existing note.",
      "The system shall allow users to create new categories.",
      "The system shall allow users to edit an existing category, including its name and color.",
      "The system shall allow users to delete a selected category, along with any tasks contained within it.",
      "The system shall allow users to display all tasks and subtasks in a flat list view.",
      "The system shall allow users to expand all tasks to show their nested subtasks.",
      "The system shall allow users to collapse all tasks to hide their nested subtasks.",
      "The system shall allow users to minimize the application to the system tray.",
      "The system shall allow users to show completed tasks in the task list.",
      "The system shall allow users to hide completed tasks from the task list.",
      "The system shall allow users to exit the program.",
      "The system shall allow users to export all tasks to a CSV (Comma Separated Values) file.",
      "The system shall allow users to backup the database to a default SQLite file.",
      "The system shall allow users to backup the database to a user-specified SQLite file and location.",
      "The system shall allow users to configure program options, including appearance (menu, toolbar, category-bar), language, currency, and backup behavior.",
      "The system shall allow users to check for available software updates.",
      "The system shall provide a function to visit the official Todomoo Website.",
      "The system shall provide a function to visit the Todomoo project page on SourceForge.net.",
      "The system shall display information about Todomoo (license, creators, etc.).",
      "The system shall allow users to sort tasks by attributes such as creation time, priority, and due date."
    ],
    "non_functional_requirements": [
      "The system shall be available in English, Italian, French, and Portuguese.",
      "The system shall be easy to use.",
      "The system shall be fully portable, utilizing SQLite for data storage.",
      "The system shall be free and open source under the GPL (General Public License).",
      "The system shall be compatible with any Unix-like operating system and Windows.",
      "The system shall have minimal memory requirements.",
      "The system shall have minimal disk space requirements.",
      "The system shall have minimal processing power requirements.",
      "The system shall provide user ease and functionality without any charge.",
      "The system shall offer handy organization tools.",
      "The system shall have a practical user interface."
    ],
    "constraints": [
      "All contributors must accept and agree to the terms and conditions of the GPL license.",
      "A new task cannot be added if the 'name' field is not completed.",
      "A new task cannot be added if there is no available category.",
      "A new subtask cannot be added if the 'name' field is not completed.",
      "A new subtask cannot be added if a parent task has not been selected.",
      "An edited task cannot be saved if its 'name' field is left empty.",
      "The 'Edit task' function cannot be activated if no task is selected.",
      "To move a task, at least one different category or parent task must exist as a target.",
      "A task must be selected before initiating the 'Move task' function.",
      "A task or subtask must be selected before initiating the 'Delete task' function.",
      "A selected task must be uncompleted before initiating the 'Mark task completed' function.",
      "A selected task must be completed before initiating the 'Mark task uncompleted' function.",
      "A task must be selected before initiating the 'Start task timer' function.",
      "A task must be selected before initiating the 'Pause task timer' function.",
      "A task must be selected before initiating the 'Edit payment details' function.",
      "A task must be selected before initiating the 'New note' function.",
      "A note must be selected to be deleted.",
      "A task must be selected before initiating the 'View notes' function.",
      "The selected task must have at least one note to view notes.",
      "A new category cannot be added if the 'name' field is not completed.",
      "An edited category cannot be saved if its 'name' field is left empty.",
      "The 'Edit category' function cannot be activated if no category is selected.",
      "A category must be selected before initiating the 'Delete category' function.",
      "Completed tasks must be hidden to enable the 'Show completed tasks' function.",
      "Completed tasks must be visible to enable the 'Hide completed tasks' function.",
      "The user must complete the filename when exporting tasks to CSV.",
      "The user must complete the filename when backing up the database to a specified file.",
      "An active Internet connection is required for the 'Check for updates' function.",
      "An active Internet connection is required for the 'Visit Todomoo Website' function.",
      "An active Internet connection is required for the 'Visit project page on SourceForge.net' function.",
      "The system requires the existence of a graphics card and a graphical interface.",
      "A network interface card is required for functions that connect to the Internet."
    ],
    "uml_entities": [
      {
        "name": "Task",
        "attributes": [
          "name: String",
          "color: String",
          "description: String",
          "priority: String",
          "dueDate: Date",
          "isCompleted: Boolean",
          "timer: TimeDuration",
          "paymentDetails: PaymentDetails",
          "notes: List<Note>",
          "subtasks: List<Task>"
        ],
        "methods": [
          "create()",
          "edit(fields: Map<String, Any>)",
          "move(newLocation: Any)",
          "delete()",
          "markCompleted()",
          "markUncompleted()",
          "startTimer()",
          "pauseTimer()",
          "resetTimer()",
          "sumSubtasksTimers()",
          "addNote(note: Note)",
          "deleteNote(note: Note)",
          "addSubtask(subtask: Task)",
          "removeSubtask(subtask: Task)"
        ]
      },
      {
        "name": "Category",
        "attributes": [
          "name: String",
          "color: String",
          "tasks: List<Task>"
        ],
        "methods": [
          "create()",
          "edit(fields: Map<String, Any>)",
          "delete()",
          "addTask(task: Task)",
          "removeTask(task: Task)"
        ]
      },
      {
        "name": "Note",
        "attributes": [
          "content: String"
        ],
        "methods": [
          "create()",
          "edit(content: String)",
          "delete()"
        ]
      },
      {
        "name": "PaymentDetails",
        "attributes": [
          "paymentPerHour: Decimal",
          "paymentForCompletion: Decimal",
          "paid: Boolean",
          "termsOfPayment: String",
          "paymentNote: String"
        ],
        "methods": [
          "edit(fields: Map<String, Any>)",
          "sumSubtasksCosts()"
        ]
      },
      {
        "name": "TodomooApplication",
        "attributes": [
          "currentViewMode: ViewMode",
          "currentSortAttribute: SortAttribute",
          "showCompleted: Boolean",
          "language: String",
          "currency: String",
          "autoBackupOnExit: Boolean",
          "theme: AppearanceSettings",
          "toolbarVisible: Boolean",
          "categoryBarVisible: Boolean"
        ],
        "methods": [
          "initialize()",
          "displayWarning(message: String)",
          "displayConfirmation(message: String)",
          "changeView(viewMode: ViewMode)",
          "expandAllTasks()",
          "collapseAllTasks()",
          "minimizeToTray()",
          "exportTasksToCSV(filename: String, location: String)",
          "backupDatabase(filename: String, location: String)",
          "configureOptions(options: Map<String, Any>)",
          "checkForUpdates()",
          "openURL(url: String)",
          "displayAboutInfo()",
          "terminateProgram()"
        ]
      }
    ],
    "relationships": [
      {
        "from": "Category",
        "to": "Task",
        "type": "aggregation",
        "label": "contains 0..*"
      },
      {
        "from": "Task",
        "to": "Task",
        "type": "aggregation",
        "label": "contains 0..* subtasks"
      },
      {
        "from": "Task",
        "to": "PaymentDetails",
        "type": "composition",
        "label": "has 1"
      },
      {
        "from": "Task",
        "to": "Note",
        "type": "composition",
        "label": "has 0..* notes"
      },
      {
        "from": "TodomooApplication",
        "to": "Category",
        "type": "association",
        "label": "manages"
      },
      {
        "from": "TodomooApplication",
        "to": "Task",
        "type": "association",
        "label": "manages"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodomooUI",
          "type": "boundary"
        },
        {
          "name": "TaskController",
          "type": "control"
        },
        {
          "name": "CategoryManager",
          "type": "control"
        },
        {
          "name": "Database",
          "type": "database"
        },
        {
          "name": "TaskManager",
          "type": "control"
        },
        {
          "name": "Category",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodomooUI",
          "message": "Select 'Task: New task'"
        },
        {
          "order": 2,
          "from": "TodomooUI",
          "to": "TaskController",
          "message": "requestNewTaskForm()"
        },
        {
          "order": 3,
          "from": "TaskController",
          "to": "CategoryManager",
          "message": "getAvailableCategories()"
        },
        {
          "order": 4,
          "from": "CategoryManager",
          "to": "Database",
          "message": "queryCategories()"
        },
        {
          "order": 5,
          "from": "Database",
          "to": "CategoryManager",
          "message": "return categories"
        },
        {
          "order": 6,
          "from": "CategoryManager",
          "to": "TaskController",
          "message": "return availableCategories"
        },
        {
          "order": 7,
          "from": "TaskController",
          "to": "TodomooUI",
          "message": "displayNewTaskForm(availableCategories)"
        },
        {
          "order": 8,
          "from": "User",
          "to": "TodomooUI",
          "message": "Enter task details (name, etc.) and click 'Add'"
        },
        {
          "order": 9,
          "from": "TodomooUI",
          "to": "TaskController",
          "message": "createNewTask(taskDetails)"
        },
        {
          "order": 10,
          "from": "TaskController",
          "to": "TaskController",
          "message": "validateTaskDetails(taskDetails)"
        },
        {
          "order": 11,
          "from": "TaskController",
          "to": "TodomooUI",
          "message": "displayWarning('Name field is mandatory!') [if name is empty]"
        },
        {
          "order": 12,
          "from": "User",
          "to": "TodomooUI",
          "message": "Correct task details and click 'Add'"
        },
        {
          "order": 13,
          "from": "TodomooUI",
          "to": "TaskController",
          "message": "createNewTask(correctedTaskDetails)"
        },
        {
          "order": 14,
          "from": "TaskController",
          "to": "TaskManager",
          "message": "addTask(correctedTaskDetails)"
        },
        {
          "order": 15,
          "from": "TaskManager",
          "to": "Category",
          "message": "addTask(newTask)"
        },
        {
          "order": 16,
          "from": "TaskManager",
          "to": "Database",
          "message": "saveTask(newTask)"
        },
        {
          "order": 17,
          "from": "Database",
          "to": "TaskManager",
          "message": "taskSavedConfirmation()"
        },
        {
          "order": 18,
          "from": "TaskManager",
          "to": "TaskController",
          "message": "taskAddedSuccessfully()"
        },
        {
          "order": 19,
          "from": "TaskController",
          "to": "TodomooUI",
          "message": "refreshTaskList()"
        },
        {
          "order": 20,
          "from": "TodomooUI",
          "to": "User",
          "message": "Display updated task list with new task"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Todomoo Application",
        "use_cases": [
          {
            "name": "Create New Task",
            "alias": "UC1"
          },
          {
            "name": "Create New Subtask",
            "alias": "UC2"
          },
          {
            "name": "Edit Task",
            "alias": "UC3"
          },
          {
            "name": "Move Task",
            "alias": "UC4"
          },
          {
            "name": "Delete Task",
            "alias": "UC5"
          },
          {
            "name": "Mark Task Completed",
            "alias": "UC6"
          },
          {
            "name": "Mark Task Uncompleted",
            "alias": "UC7"
          },
          {
            "name": "Start Task Timer",
            "alias": "UC8"
          },
          {
            "name": "Pause Task Timer",
            "alias": "UC9"
          },
          {
            "name": "Edit Task Payment Details",
            "alias": "UC10"
          },
          {
            "name": "Add Task Note",
            "alias": "UC11"
          },
          {
            "name": "View Task Notes",
            "alias": "UC12"
          },
          {
            "name": "Delete Task Note",
            "alias": "UC13"
          },
          {
            "name": "Create New Category",
            "alias": "UC14"
          },
          {
            "name": "Edit Category",
            "alias": "UC15"
          },
          {
            "name": "Delete Category",
            "alias": "UC16"
          },
          {
            "name": "Apply Flat View",
            "alias": "UC17"
          },
          {
            "name": "Expand All Tasks",
            "alias": "UC18"
          },
          {
            "name": "Collapse All Tasks",
            "alias": "UC19"
          },
          {
            "name": "Minimize to Tray",
            "alias": "UC20"
          },
          {
            "name": "Show Completed Tasks",
            "alias": "UC21"
          },
          {
            "name": "Hide Completed Tasks",
            "alias": "UC22"
          },
          {
            "name": "Export Tasks to CSV",
            "alias": "UC23"
          },
          {
            "name": "Backup Database",
            "alias": "UC24"
          },
          {
            "name": "Backup Database As",
            "alias": "UC25"
          },
          {
            "name": "Configure Application Options",
            "alias": "UC26"
          },
          {
            "name": "Check for Updates",
            "alias": "UC27"
          },
          {
            "name": "Visit Todomoo Website",
            "alias": "UC28"
          },
          {
            "name": "Visit Project Page on SourceForge",
            "alias": "UC29"
          },
          {
            "name": "View About Information",
            "alias": "UC30"
          },
          {
            "name": "Exit Application",
            "alias": "UC31"
          },
          {
            "name": "Sort Tasks",
            "alias": "UC32"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        },
        {
          "from": "A1",
          "to": "UC7"
        },
        {
          "from": "A1",
          "to": "UC8"
        },
        {
          "from": "A1",
          "to": "UC9"
        },
        {
          "from": "A1",
          "to": "UC10"
        },
        {
          "from": "A1",
          "to": "UC11"
        },
        {
          "from": "A1",
          "to": "UC12"
        },
        {
          "from": "A1",
          "to": "UC13"
        },
        {
          "from": "A1",
          "to": "UC14"
        },
        {
          "from": "A1",
          "to": "UC15"
        },
        {
          "from": "A1",
          "to": "UC16"
        },
        {
          "from": "A1",
          "to": "UC17"
        },
        {
          "from": "A1",
          "to": "UC18"
        },
        {
          "from": "A1",
          "to": "UC19"
        },
        {
          "from": "A1",
          "to": "UC20"
        },
        {
          "from": "A1",
          "to": "UC21"
        },
        {
          "from": "A1",
          "to": "UC22"
        },
        {
          "from": "A1",
          "to": "UC23"
        },
        {
          "from": "A1",
          "to": "UC24"
        },
        {
          "from": "A1",
          "to": "UC25"
        },
        {
          "from": "A1",
          "to": "UC26"
        },
        {
          "from": "A1",
          "to": "UC27"
        },
        {
          "from": "A1",
          "to": "UC28"
        },
        {
          "from": "A1",
          "to": "UC29"
        },
        {
          "from": "A1",
          "to": "UC30"
        },
        {
          "from": "A1",
          "to": "UC31"
        },
        {
          "from": "A1",
          "to": "UC32"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-5f81360c/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-5f81360c/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
