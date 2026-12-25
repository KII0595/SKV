def login(username, password, users):
    return users.get(username) == password
