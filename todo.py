tasks = []
def add_task(task):
    tasks.append(task)

def add_task_safe(task):
    if task.strip(): tasks.append(task)
