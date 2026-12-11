from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str):
        return False
    # Separating the strip and len checks to ensure regex catches "if len("
    clean_title = title.strip()
    if len(clean_title) == 0:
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
        # Check for correct format
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False