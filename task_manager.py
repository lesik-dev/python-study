with open("tasks.txt", "w", encoding="utf-8") as file:
    file.write("Python|Вивчити функції|done\nEnglish|Повторити Present Simple|todo\nGym|Зробити тренування|done\n")

def load_tasks(filename):
    with open(filename, "r", encoding="utf-8") as file:
        tasks = []
        for line in file:
            result = {}
            line = line.strip()
            line = line.split("|")
            result["name"] = line[0]
            result["description"] = line[1]
            result["status"] = line[2]
            tasks.append(result)
        return tasks


def display_tasks(tasks):
    for task in tasks:
        print(f"{task['name']} - {task['description']} [{task['status']}]")


def find_task_by_name(tasks, name):
    for task in tasks:
        if task["name"] == name:
            return task
    return None


def count_by_status(tasks, status):
    count = 0
    for task in tasks:
        if task["status"] == status:
            count += 1
    return count


def mark_task_done(tasks, name):
    for task in tasks:
        if task["name"] == name:
            task["status"] = "done"
            return True
    return False


def delete_task(tasks, name):
    for task in tasks:
        if task["name"] == name:
            tasks.remove(task)
            return True
    return False


def save_tasks(tasks, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for task in tasks:
            final = f"{task['name']}|{task['description']}|{task['status']}\n"
            file.write(final)


def add_task(tasks, name, description, status="todo"):
    result = {}
    result["name"] = name
    result["description"] = description
    result["status"] = status
    tasks.append(result)


my_tasks = load_tasks("tasks.txt")
add_task(my_tasks, "Guitar", "Practice chords")
save_tasks(my_tasks, "tasks.txt")
display_tasks(load_tasks("tasks.txt"))

print(mark_task_done(my_tasks, "English"))
save_tasks(my_tasks, "tasks.txt")
display_tasks(load_tasks("tasks.txt"))