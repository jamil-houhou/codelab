from functools import wraps

current_user = {"name": "sara", "role": "student"}

def require_role(role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if current_user["role"] != role:
                print(f"403 Forbidden: {fn.__name__} needs role '{role}'")
                return None
            return fn(*args, **kwargs)
        return wrapper
    return decorator

@require_role("teacher")
def edit_marks():
    print("Marks updated")

@require_role("student")
def view_marks():
    print("Your mark: 16/20")

view_marks()
edit_marks()
current_user["role"] = "teacher"
edit_marks()
