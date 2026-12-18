import json
from textual.app import App, ComposeResult
from textual.coordinate import Coordinate
from textual.containers import HorizontalGroup, VerticalScroll, Horizontal
from textual.reactive import reactive
from textual.widgets import Button, DataTable, Digits, Footer, Header, Input
from textual.widget import Widget
from rich.text import Text


def open_tasks(mode: str):
    with open("tasks.json", mode, encoding="utf-8") as f:
        return f

class TimeBlock(Digits):
    """A widget to display time block of a a task"""

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""


class TableApp(Widget):
    def compose(self) -> ComposeResult:
        yield DataTable()

    def on_mount(self) -> None:
        # Read from tasks.json first
        self.table = self.query_one(DataTable)
        self.table.add_columns("status", "tasks", "time")

        with open("tasks.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
        for task in tasks["tasks"]:
            if task["status"] == "\u2611":
                self.table.add_row(task["status"], Text(task["task"], style="strike dim"), task["time_block"])    
            else:
                self.table.add_row(task["status"], task["task"], task["time_block"])

        # self.table.add_rows(TASKS[1:])

    def add_task(self, task, time_block):
        self.table.add_row("☐", task, time_block)
        
        # Append task to tasks.json
        new_task = {"status": "☐","task": task,"time_block": time_block}
        with open("tasks.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
            tasks["tasks"].append(new_task)

        with open("tasks.json", "w", encoding="utf-8") as f:            
            json.dump(tasks, f, indent=4)
            f.truncate()

    def delete_task(self):
        # Delete task from tasks.json
        pass

    def modify_task(self, row_index, new_task, new_time):
        self.table.update_cell_at(Coordinate(row_index, 1), new_task)
        self.table.update_cell_at(Coordinate(row_index, 2), new_time)

        # Update task from tasks.json
        with open("tasks.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
            tasks["tasks"][row_index]["task"] = new_task
            tasks["tasks"][row_index]["time_block"] = new_time

        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)
            f.truncate()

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
        self.editing_row: int | None = None
        yield Header()
        yield TableApp()
        yield InputField()
        yield Footer()

    def action_add_task(self) -> None:
        """Show the input bar and focus the task input."""
        self.editing_row = None
        input_field = self.query_one(InputField)
        input_field.display = True
        self.query_one("#left-input", Input).focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Move to the next input, or submit and hide"""
        if event.input.id == "left-input":
            self.query_one("#right-input", Input).focus()
        elif event.input.id == "right-input":
            task_input = self.query_one("#left-input", Input)
            time_input = self.query_one("#right-input", Input)

            # Validate Data
            if task_input.value.strip():
                if self.editing_row == None:
                    # Add data as task
                    self.query_one(TableApp).add_task(
                        task_input.value.strip(),
                        time_input.value.strip(),
                    )
                else:
                    # Modify the selected task
                    self.query_one(TableApp).modify_task(
                        self.editing_row,
                        task_input.value.strip(),
                        time_input.value.strip(),
                    )

            # Clear, hide, and refocus the table
            task_input.value = ""
            time_input.value = ""
            self.query_one(InputField).display = False
            self.query_one(DataTable).focus()

    def action_delete_task(self) -> None:
        """Delete task"""
        # Get selected row 
        # Delete the row    
        table = self.query_one(DataTable)
        # row_values = table.get_row_at(table.cursor_row)

    def on_data_table_cell_selected(self, event: DataTable.CellSelected) -> None:
        """What happens when a cell is highlighted, and the Enter buttoon is clicked"""
        # Get selected task 
        # Mark as done by chnaging [] to [x]
        if event.coordinate.column == 0:
            current_status = str(event.value)
            if current_status == "☐":
                new_status = "☑"   
                event.data_table.update_cell_at(event.coordinate, Text(new_status))

                task_coord = Coordinate(event.coordinate.row, 1)
                task_name = str(event.data_table.get_cell_at(task_coord))
                event.data_table.update_cell_at(task_coord, Text(task_name, style="strike dim"))
            else:
                new_status = "☐"   
                event.data_table.update_cell_at(event.coordinate, Text(new_status))

                task_coord = Coordinate(event.coordinate.row, 1)
                task_name = str(event.data_table.get_cell_at(task_coord))
                event.data_table.update_cell_at(task_coord, Text(task_name))

        else:
            task_coord = Coordinate(event.coordinate.row, 1)
            task_name = str(event.data_table.get_cell_at(task_coord))

            time_coord = Coordinate(event.coordinate.row, 2)
            time_block = str(event.data_table.get_cell_at(time_coord))

            input_field = self.query_one(InputField)
            input_field.display = True

            task_input = self.query_one("#left-input", Input)
            time_input = self.query_one("#right-input", Input)

            task_input.value = task_name       # <- Populate inputs
            time_input.value = time_block

            self.editing_row = event.coordinate.row

            self.query_one("#left-input", Input).focus()                        


if __name__ == "__main__":
    app = HabitTracker()
    app.run()

