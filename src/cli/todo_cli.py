"""Menu-driven interface for the todo application."""

from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from src.services.task_manager import TaskManager
from src.repositories.task_repository import TaskRepository


class TodoCLI:
    """Provides a menu-driven interface without flags. Loops continuously until the user selects Exit."""

    def __init__(self, task_manager: TaskManager):
        """Initialize the CLI with a task manager."""
        self.task_manager = task_manager
        self.console = Console()

    def display_menu(self):
        """Display the main menu options."""
        self.console.print("\n[bold blue]AI-Native Todo Application[/bold blue]")
        self.console.print("1. Add Task")
        self.console.print("2. Update Task")
        self.console.print("3. Delete Task")
        self.console.print("4. Mark Task Complete")
        self.console.print("5. Mark Task Incomplete")
        self.console.print("6. Search Tasks")
        self.console.print("7. Filter Tasks")
        self.console.print("8. Sort Tasks")
        self.console.print("9. View All Tasks")
        self.console.print("10. Exit")

    def display_tasks_table(self, tasks, title="Tasks"):
        """Display tasks in a rich table format."""
        if not tasks:
            self.console.print("[yellow]No tasks found.[/yellow]")
            return

        table = Table(title=title)
        table.add_column("ID", style="dim", width=5)
        table.add_column("Title", style="bold")
        table.add_column("Description")
        table.add_column("Priority", justify="center")
        table.add_column("Category", style="dim")
        table.add_column("Status", justify="center")

        for task in tasks:
            status = "[green]✓[/green]" if task.completed else "[red]✗[/red]"
            table.add_row(
                str(task.id),
                task.title,
                task.description,
                task.priority,
                task.category if task.category else "-",
                status
            )

        self.console.print(table)

    def run(self):
        """Main application loop."""
        try:
            while True:
                self.display_menu()
                try:
                    choice = Prompt.ask("[bold]Select an option[/bold]", choices=[
                        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"
                    ])
                except KeyboardInterrupt:
                    self.console.print("\n[yellow]Exiting application...[/yellow]")
                    break

                if choice == "1":
                    self.add_task()
                elif choice == "2":
                    self.update_task()
                elif choice == "3":
                    self.delete_task()
                elif choice == "4":
                    self.mark_complete()
                elif choice == "5":
                    self.mark_incomplete()
                elif choice == "6":
                    self.search_tasks()
                elif choice == "7":
                    self.filter_tasks()
                elif choice == "8":
                    self.sort_tasks()
                elif choice == "9":
                    self.view_all_tasks()
                elif choice == "10":
                    self.console.print("[yellow]Exiting application...[/yellow]")
                    break

                # Pause to show results before displaying menu again
                if choice != "10":
                    input("\nPress Enter to continue...")
        finally:
            # Ensure tasks are saved on exit
            self.console.print("[green]Saving tasks before exit...[/green]")

    def add_task(self):
        """Add a new task."""
        try:
            title = Prompt.ask("[bold]Enter task title[/bold]")
            description = Prompt.ask("[bold]Enter task description (optional)[/bold]", default="")
            priority = Prompt.ask("[bold]Enter priority (High/Medium/Low)[/bold]",
                                choices=["High", "Medium", "Low"], default="Medium")
            category = Prompt.ask("[bold]Enter category (optional)[/bold]", default="")

            task = self.task_manager.add_task(
                title=title,
                description=description,
                priority=priority,
                category=category
            )
            self.console.print(f"[green]Task added successfully with ID: {task.id}[/green]")
        except ValueError as e:
            self.console.print(f"[red]Error: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def update_task(self):
        """Update an existing task."""
        try:
            task_id = int(Prompt.ask("[bold]Enter task ID to update[/bold]"))

            # Check if task exists
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                self.console.print(f"[red]Task with ID {task_id} not found.[/red]")
                return

            self.console.print(f"Current task: {task.title}")
            title = Prompt.ask("[bold]Enter new title (leave blank to keep current)[/bold]", default=task.title)
            description = Prompt.ask("[bold]Enter new description (leave blank to keep current)[/bold]", default=task.description)
            priority = Prompt.ask("[bold]Enter new priority (High/Medium/Low, leave blank to keep current)[/bold]",
                                choices=["High", "Medium", "Low", ""], default=task.priority)
            category = Prompt.ask("[bold]Enter new category (leave blank to keep current)[/bold]", default=task.category)

            # Only update fields that were changed (not empty strings)
            update_kwargs = {}
            if title != task.title:
                update_kwargs['title'] = title
            if description != task.description:
                update_kwargs['description'] = description
            if priority != task.priority:
                update_kwargs['priority'] = priority
            if category != task.category:
                update_kwargs['category'] = category

            if update_kwargs:
                success = self.task_manager.update_task(task_id, **update_kwargs)
                if success:
                    self.console.print(f"[green]Task {task_id} updated successfully.[/green]")
                else:
                    self.console.print(f"[red]Failed to update task {task_id}.[/red]")
            else:
                self.console.print("[yellow]No changes made to the task.[/yellow]")
        except ValueError as e:
            self.console.print(f"[red]Error: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def delete_task(self):
        """Delete a task."""
        try:
            task_id = int(Prompt.ask("[bold]Enter task ID to delete[/bold]"))

            # Confirm deletion
            confirm = Confirm.ask(f"[bold red]Are you sure you want to delete task {task_id}?[/bold red]")
            if not confirm:
                self.console.print("[yellow]Deletion cancelled.[/yellow]")
                return

            success = self.task_manager.delete_task(task_id)
            if success:
                self.console.print(f"[green]Task {task_id} deleted successfully.[/green]")
            else:
                self.console.print(f"[red]Task with ID {task_id} not found.[/red]")
        except ValueError as e:
            self.console.print(f"[red]Error: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def mark_complete(self):
        """Mark a task as complete."""
        try:
            task_id = int(Prompt.ask("[bold]Enter task ID to mark complete[/bold]"))

            success = self.task_manager.mark_complete(task_id)
            if success:
                self.console.print(f"[green]Task {task_id} marked as complete.[/green]")
            else:
                self.console.print(f"[red]Task with ID {task_id} not found.[/red]")
        except ValueError as e:
            self.console.print(f"[red]Error: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def mark_incomplete(self):
        """Mark a task as incomplete."""
        try:
            task_id = int(Prompt.ask("[bold]Enter task ID to mark incomplete[/bold]"))

            success = self.task_manager.mark_incomplete(task_id)
            if success:
                self.console.print(f"[green]Task {task_id} marked as incomplete.[/green]")
            else:
                self.console.print(f"[red]Task with ID {task_id} not found.[/red]")
        except ValueError as e:
            self.console.print(f"[red]Error: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def search_tasks(self):
        """Search tasks by keyword."""
        try:
            keyword = Prompt.ask("[bold]Enter keyword to search[/bold]")

            tasks = self.task_manager.search_tasks(keyword)
            self.display_tasks_table(tasks, f"Search Results for '{keyword}'")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def filter_tasks(self):
        """Filter tasks by criteria."""
        try:
            status_input = Prompt.ask("[bold]Filter by status (completed/incomplete/all)[/bold]",
                                    choices=["completed", "incomplete", "all"], default="all")
            priority_input = Prompt.ask("[bold]Filter by priority (High/Medium/Low/all)[/bold]",
                                      choices=["High", "Medium", "Low", "all"], default="all")
            category_input = Prompt.ask("[bold]Filter by category (or 'all')[/bold]", default="all")

            # Map inputs to actual filter values
            status = None if status_input == "all" else (status_input == "completed")
            priority = None if priority_input == "all" else priority_input
            category = None if category_input == "all" else category_input

            tasks = self.task_manager.filter_tasks(status, priority, category)
            filter_desc = f"Filtered by: status={status_input}, priority={priority_input}, category={category_input}"
            self.display_tasks_table(tasks, f"Filtered Tasks - {filter_desc}")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def sort_tasks(self):
        """Sort tasks by criteria."""
        try:
            sort_by = Prompt.ask("[bold]Sort by (title/priority/created_date/updated_date/completed)[/bold]",
                               choices=["title", "priority", "created_date", "updated_date", "completed"],
                               default="title")

            tasks = self.task_manager.sort_tasks(sort_by)
            self.display_tasks_table(tasks, f"Tasks Sorted by {sort_by}")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")

    def view_all_tasks(self):
        """View all tasks."""
        try:
            tasks = self.task_manager.get_all_tasks()
            self.display_tasks_table(tasks, "All Tasks")
        except Exception as e:
            self.console.print(f"[red]An error occurred: {str(e)}[/red]")


def main():
    """Application entry point."""
    # Initialize repository and manager
    repository = TaskRepository()
    task_manager = TaskManager(repository)
    cli = TodoCLI(task_manager)

    print("Starting AI-Native Todo Application...")
    # Loading tasks on startup is handled automatically by the repository
    cli.run()


if __name__ == "__main__":
    main()