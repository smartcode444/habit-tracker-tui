import json
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll, Horizontal
from textual.reactive import reactive
from textual.widgets import Button, DataTable, Digits, Footer, Header, Input
from textual.widget import Widget

#tasks = json.load("tasks.json")
from textual.app import App, ComposeResult
from textual.widgets import DataTable

TASKS = [
    ("status", "tasks", "time"),
    ("[]", "Apply for SIWES/IT", "00:00 - 02:00"),
    ("[]", "Work out", "07:00 - 08:00"),
    ("[]", "Study the word of GOD", "08:30 - 09:00"),
    ("[]", "Build games", "10:00 - 12:00"),
    ("[]", "Build side projects", "14:00 - 16:00"),
    ("[]", "Freelance", "19:00 - 22:00"),
]

class TimeBlock(Digits):
    """A widget to display time block of a a task"""

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""


class TableApp(Widget):
    def compose(self) -> ComposeResult:
        yield DataTable()

    def on_mount(self) -> None:
        self.table = self.query_one(DataTable)
        self.table.add_columns(*TASKS[0])
        self.table.add_rows(TASKS[1:])

    def add_task(self, task, time_block):
        self.table.add_rows(("[]", task, time_block))

    def delete_task(self):
        pass

class InputField(Horizontal):
    def compose(self) -> ComposeResult:
        yield Input(placeholder="Task: ", id="left-input")
        yield Input(placeholder="Time Block: ", id="right-input")

class HabitTracker(App):
    """Habit tracker"""
    CSS_PATH = "habit-tracker.tcss"
    BINDINGS = [
        ("a", "add_task", "Add task"),
        ("r", "delete_task", "Delete task"),
    ]

    # ("d", "mark_done", "Mark as done"), - Change to enter key

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield TableApp()
        yield InputField()
        yield Footer()

    def action_add_task(self) -> None:
        """Add task"""
        # Collect task and time block data
        
        # Call TableApp().add_task(...)

    def action_delete_task(self) -> None:
        """Delete task"""
        # Get selected row 
        # Delete the row

    def action_mark_done(self) -> None:
        """Mark selected task as done"""
        # Get selected task 
        # Mark as done by chnaging [] to [x]

    def action_mark_undone(self) -> None:
        """Mark selected task as Undone"""
        # Get selected task 
        # Mark as done by chnaging [x] to []

if __name__ == "__main__":
    app = HabitTracker()
    app.run()

