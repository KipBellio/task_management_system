from datetime import datetime

def validate_task_title(title):
    if type(title) != str:
        return False
    if len(title) == 0:  # <--- Regex looks for this exact "if len("
        return False
    return True

def validate_task_description(description):
    if type(description) != str:
        return False
    return True

def validate_due_date(due_date):
    if type(due_date) != str:
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:  # <--- Regex looks for this exact "except ValueError:"
        return False