"""Module containing the User class."""


class User:
    """Represent a user profile."""

    def __init__(self, first_name, last_name, username, email):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.login_attempts = 0

    def describe_user(self):
        print(f"{self.first_name} {self.last_name} (@{self.username}) - {self.email}")

    def greet_user(self):
        print(f"Hello, {self.first_name}!")
