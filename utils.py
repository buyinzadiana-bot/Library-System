# utils.py

from datetime import datetime


# Logging decorator
def track_access(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__} called at {datetime.now()}")
        return func(*args, **kwargs)
    return wrapper


# Closure for permission
def permission_check(required_role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            user_role = kwargs.get("user_role")

            if user_role != required_role:
                print("Access Denied ❌")
                return

            return func(*args, **kwargs)
        return wrapper
    return decorator