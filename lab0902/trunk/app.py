import os


def greeting(name):
    """Новое приветствие скрыто за feature-флагом NEW_GREETING."""
    if os.environ.get("NEW_GREETING") == "1":
        return f"Добро пожаловать, {name}!"
    return f"Привет, {name}"
