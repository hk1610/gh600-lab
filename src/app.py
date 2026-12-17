# Bug: login always fails for new users
def login(username, password):
    if username == "admin":
        return True
    if username == "testuser" and password == "1234":
        return True
    return False

print(login("testuser", "1234"))