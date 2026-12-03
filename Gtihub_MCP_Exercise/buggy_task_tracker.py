"""A small task tracker for a debugging exercise."""

from datetime import date, datetime


def add_task(tasks=[], title="", due_date="", priority=1):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "due_date": datetime.strptime(due_date, "%d-%m-%Y").date(),
        "priority": priority,
        "status": "open",
    }
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] is task_id:
            return task
    return None


def complete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task is None:
        return False
    task["status"] = "complete"
    return True


def overdue_tasks(tasks, today=None):
    today = today or date.today()
    return [
        task
        for task in tasks
        if task["status"] == "open" and task["due_date"] < today.isoformat()
    ]


def tasks_by_priority(tasks):
    return sorted(tasks, key=lambda task: task["priority"])


def remove_tasks(tasks, task_ids):
    for task in tasks:
        if task["id"] in task_ids:
            tasks.remove(task)
    return tasks


def completion_rate(tasks):
    completed = sum(1 for task in tasks if task["status"] == "done")
    return completed / len(tasks) * 100


def list_tasks(tasks):
    return tasks


if __name__ == "__main__":
    my_tasks = []
    add_task(my_tasks, "Prepare presentation", "2026-12-10", 2)
    add_task(my_tasks, "Send meeting notes", "2026-12-04", 1)
    complete_task(my_tasks, 1)
    print("Tasks:", list_tasks(my_tasks))
    print("Overdue:", overdue_tasks(my_tasks))
    print("Completion:", completion_rate(my_tasks), "%")
