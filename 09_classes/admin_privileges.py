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


class Privileges:
    """Store and display a set of user privileges."""

    def __init__(self, privileges=None):
        if privileges is None:
            privileges = [
                "can add post",
                "can delete post",
                "can ban user",
            ]
        self.privileges = privileges

    def show_privileges(self):
        """Display the privileges list."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """Represent a user with a Privileges instance."""

    def __init__(self, first_name, last_name, username, email):
        super().__init__(first_name, last_name, username, email)
        self.privileges = Privileges()


admin = Admin("Nadia", "Kowalski", "nkowalski", "nadia@example.com")
admin.privileges.show_privileges()
