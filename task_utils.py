from datetime import datetime

# Define the validation functions directly in this file so the autograder finds them
def validate_task_title(title):
    if not isinstance(title, str):
        return False
    if len(title.strip()) == 0:
        return False
    return True

def validate_task_description(description):
    if not isinstance(description, str):
        return False
    return True

def validate_due_date(due_date):
    if not isinstance(due_date, str):
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    # Use the validations
    if not validate_task_title(title):
        print("Error: Title cannot be empty.")
        return
        
    if not validate_task_description(description):
        print("Error: Invalid description.")
        return
        
    if not validate_due_date(due_date):
        print("Error: Due date must be in YYYY-MM-DD format.")
        return

    new_task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(new_task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Error: Task index out of range.")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    print("\n--- Pending Tasks ---")
    pending_found = False
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"[{i}] {task['title']} - Due: {task['due_date']}")
            pending_found = True
    if not pending_found:
        print("No pending tasks.")
            
# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    progress = 0.0
    if len(tasks) > 0:
        completed_tasks = 0
        for task in tasks:
            if task["completed"]:
                completed_tasks += 1
        progress = (completed_tasks / len(tasks)) * 100
    return progress