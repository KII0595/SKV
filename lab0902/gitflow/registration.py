def register(username, password, users):
    if username in users:
        return False
    users[username] = password
    return True
