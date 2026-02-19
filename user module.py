def login(username, password):
    """
    Checks if the provided username and password match the expected values.
    In a real application, you would check a database or file.
    """
    # Predefined valid credentials for this simple example
    valid_username = "admin"
    valid_password = "password123"

    if username == valid_username and password == valid_password:
        return True  # Authentication successful
    else:
        return False # Authentication failed
def change_password(username, new_password):
    # This "commits" the change to our dictionary
    user_db[username] = new_password
    print(f"--- Commit Successful: Password updated for {username} ---")

def main():
    # Prompt the user for input
    user_input = input("Enter your username: ")
    pass_input = input("Enter your password: ") # Use getpass for production to hide input

    # Check credentials
    if login(user_input, pass_input):
        print("Login successful! Welcome, {}.".format(user_input))
    else:
        print("Invalid username or password.")

if __name__ == "__main__":
    main()
