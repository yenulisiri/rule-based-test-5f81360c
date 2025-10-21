class Note:
    def __init__(self, content: str=""):
        self.content = content
    def create(self):
            print(f"Note '{self.content[:20]}
        ...' created and saved.")
            return True
    def edit(self, content: str):
        pass
    def delete(self):
        pass

class Category:
    def __init__(self, name: str="", color: str="", tasks: List[Task]=None, contains 0..*=None):
        self.name = name
        self.color = color
        self.tasks = tasks
        self.contains 0..* = contains 0..*
    def create(self):
            print(f"Category '{self.name}
        ' created and saved.")
            return True
    def edit(self, fields: Map<String):
        pass
    def delete(self):
        pass
    def addTask(self, task: Task):
            if task not in self.tasks:
                self.tasks.append(task)
                print(f"Task '{task.name}
        ' added to category '{self.name}
        '.")
    def removeTask(self, task: Task):
        if task in self.task:
            self.task.remove(task)

class PaymentDetails:
    def __init__(self, paymentPerHour: Decimal=None, paymentForCompletion: Decimal=None, paid: bool=False, termsOfPayment: str="", paymentNote: str=""):
        self.paymentPerHour = paymentPerHour
        self.paymentForCompletion = paymentForCompletion
        self.paid = paid
        self.termsOfPayment = termsOfPayment
        self.paymentNote = paymentNote
    def edit(self, fields: Map<String):
        for key, value in fields.items():
            if hasattr(self, key):
                setattr(self, key, value)
        print("Payment details updated.")
    def sumSubtasksCosts(self):
        pass

class Task:
    def __init__(self, name: str="", color: str="", description: str="", priority: str="", dueDate: datetime.date=datetime.date.today(), isCompleted: bool=False, timer: TimeDuration=None, paymentDetails: PaymentDetails=None, notes: List[Note]=None, subtasks: List[Task]=None, contains 0..* subtasks=None, has 1=None, has 0..* notes=None):
        self.name = name
        self.color = color
        self.description = description
        self.priority = priority
        self.dueDate = dueDate
        self.isCompleted = isCompleted
        self.timer = timer
        self.paymentDetails = paymentDetails
        self.notes = notes
        self.subtasks = subtasks
        self.contains 0..* subtasks = contains 0..* subtasks
        self.has 1 = has 1
        self.has 0..* notes = has 0..* notes
    def create(self):
            print(f"Task '{self.name}
        ' created and saved.")
            return True
    def edit(self, fields: Map<String):
        pass
    def move(self, newLocation: Any):
        pass
    def delete(self):
        pass
    def markCompleted(self):
            self.isCompleted = True
            print(f"Task '{self.name}
        ' marked as completed.")
    def markUncompleted(self):
        pass
    def startTimer(self):
        pass
    def pauseTimer(self):
        pass
    def resetTimer(self):
        pass
    def sumSubtasksTimers(self):
        pass
    def addNote(self, note: Note):
        self.note.append(note)
    def deleteNote(self, note: Note):
        pass
    def addSubtask(self, subtask: Task):
            if subtask not in self.subtasks:
                self.subtasks.append(subtask)
                print(f"Subtask '{subtask.name}
        ' added to '{self.name}
        '.")
    def removeSubtask(self, subtask: Task):
        if subtask in self.subtask:
            self.subtask.remove(subtask)

class TodomooApplication:
    def __init__(self, currentViewMode: ViewMode=None, currentSortAttribute: SortAttribute=None, showCompleted: bool=False, language: str="", currency: str="", autoBackupOnExit: bool=False, theme: AppearanceSettings=None, toolbarVisible: bool=False, categoryBarVisible: bool=False):
        self.currentViewMode = currentViewMode
        self.currentSortAttribute = currentSortAttribute
        self.showCompleted = showCompleted
        self.language = language
        self.currency = currency
        self.autoBackupOnExit = autoBackupOnExit
        self.theme = theme
        self.toolbarVisible = toolbarVisible
        self.categoryBarVisible = categoryBarVisible
    def initialize(self):
        print("Todomoo Application initializing...")
        print("Initialization complete.")
    def displayWarning(self, message: str):
        pass
    def displayConfirmation(self, message: str):
        pass
    def changeView(self, viewMode: ViewMode):
        pass
    def expandAllTasks(self):
        pass
    def collapseAllTasks(self):
        pass
    def minimizeToTray(self):
        pass
    def exportTasksToCSV(self, filename: str, location: str):
            if not os.path.exists(location):
                os.makedirs(location)
            filepath = os.path.join(location, f"{filename}
        .csv")
            dummy_tasks = [
                Task("Buy groceries", "Milk, Eggs", datetime.date(2023, 12, 25), False),
                Task("Walk dog", "Morning walk", datetime.date(2023, 12, 24), True)
            ]
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(["Task Name", "Description", "Due Date", "Completed"])
                for task in dummy_tasks: # Replace with actual task retrieval
                    writer.writerow([task.name, task.description, task.dueDate, task.isCompleted])
            print(f"Tasks exported successfully to {filepath}
        ")
    def backupDatabase(self, filename: str, location: str):
        pass
    def configureOptions(self, options: Map<String):
        pass
    def checkForUpdates(self):
        pass
    def openURL(self, url: str):
        pass
    def displayAboutInfo(self):
        pass
    def terminateProgram(self):
        pass

if __name__ == "__main__":
    task = Task()
    payment_details = PaymentDetails()
    note = Note()
    try:
        task = Task(task, payment_details, note)
    except TypeError:
        task = Task()
    if hasattr(task, 'task') and getattr(task, 'task', None) is None:
        setattr(task, 'task', task)
    if hasattr(task, 'payment_details') and getattr(task, 'payment_details', None) is None:
        setattr(task, 'payment_details', payment_details)
    if hasattr(task, 'note') and getattr(task, 'note', None) is None:
        setattr(task, 'note', note)
    if hasattr(task, 'start') and callable(getattr(task, 'start')):
        task.start()

