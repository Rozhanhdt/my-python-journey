class User:
    """Represent a simple user profile."""

    def __init__(self, first_name, last_name, username, email, location):
        """Initialize user attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.location = location

    def describe_user(self):
        """Print a summary of the user's information."""
        print(
            f"User: {self.first_name} {self.last_name} (@{self.username}) | "
            f"Email: {self.email} | Location: {self.location}"
        )

    def greet_user(self):
        """Print a personalized greeting to the user."""
        print(f"Welcome back, {self.first_name}!")


user1 = User("Clara", "Lindqvist", "clara_l", "clara@example.com", "Stockholm")
user2 = User("Tariq", "Al-Mansoor", "tariq_m", "tariq@example.com", "Amman")
user3 = User("Hannah", "Okafor", "hannah_o", "hannah@example.com", "Dublin")

for user in (user1, user2, user3):
    user.describe_user()
    user.greet_user()
