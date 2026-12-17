# Bug: login always fails for new users
def login(username, password):
    if username == "admin":
        return True
    return False

print(login("testuser", "1234"))