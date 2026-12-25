def login(username, password, users):
    if not password:
        return False
    return users.get(username) == password
