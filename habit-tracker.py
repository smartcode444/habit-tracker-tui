from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.reactive import reactive
from textual.widgets import Button, Digits, Footer, Header

class TimeBlock(Digits):
    """A widget to display time block of a a task"""

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""

class Tasks(HorizontalGroup):
    """A stopwatch widget"""

    # Change state when 'Enter' button is clicked
    
    
    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button('Start', id='start', variant='success')
        yield Button('Stop', id='stop', variant='error')
        yield Button('Reset', id='reset')
        yield TimeBlock()


class HabitTracker(App):
    """Habit tracker"""

    BINDINGS = [
        ("a", "add_task", "Add task"),
        ("r", "delete_task", "Delete task"),
    ]

    # ("d", "mark_done", "Mark as done"), - Change to enter key

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_add_task(self) -> None:
        """Add task"""

    def action_delete_task(self) -> None:
        """Delete task"""

    def action_mark_done(self) -> None:
        """Mark selected task as done"""

    def action_mark_undone(self) -> None:
        """Mark selected task as Undone"""


if __name__ == "__main__":
    app = HabitTracker()
    app.run()

