import click
import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    """Reads the JSON file and returns the list of tasks."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as file:
        return json.load(file)

def save_tasks(tasks):
    """Writes the list of tasks back to the JSON file."""
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)


@click.group()
def cli():
    """✅ A Simple Command-Line Task Manager."""
    pass

@cli.command()
@click.argument('task_name')
def add(task_name):
    """Add a new task to your list."""
    tasks = load_tasks()
    tasks.append({"task": task_name, "completed": False})
    save_tasks(tasks)
    click.secho(f"Added task: '{task_name}'", fg='green')

@cli.command()
def list():
    """List all your current tasks."""
    tasks = load_tasks()
    if not tasks:
        click.secho("No tasks found. You are all caught up!", fg='blue')
        return
    
    click.secho("\nYour Tasks:", fg='cyan', bold=True)
    for index, task in enumerate(tasks, 1):
        status = "✅" if task['completed'] else "❌"
        click.echo(f"{index}. {status} {task['task']}")
    click.echo("")

@cli.command()
@click.argument('task_number', type=int)
def complete(task_number):
    """Mark a task as completed using its number."""
    tasks = load_tasks()
    if 0 < task_number <= len(tasks):
        tasks[task_number - 1]['completed'] = True
        save_tasks(tasks)
        click.secho(f"Task {task_number} marked as completed!", fg='green')
    else:
        click.secho("Error: Invalid task number.", fg='red')

@cli.command()
@click.argument('task_number', type=int)
def remove(task_number):
    """Delete a task using its number."""
    tasks = load_tasks()
    if 0 < task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)
        save_tasks(tasks)
        click.secho(f"Removed task: '{removed_task['task']}'", fg='yellow')
    else:
        click.secho("Error: Invalid task number.", fg='red')

if __name__ == '__main__':
    cli()