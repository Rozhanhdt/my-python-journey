# 8-10. Sending Messages
# Start with a copy of your program from Exercise 8-9. Write a function
# called send_messages() that prints each text message and moves each message
# to a new list called sent_messages as it's printed. After calling the function,
# print both of your lists to make sure the messages were moved correctly.


def show_messages(messages):
    """Print each message from the list."""
    for message in messages:
        print(message)


def send_messages(messages, sent_messages):
    """Print each message and move it to the sent_messages list."""
    while messages:
        current_message = messages.pop()
        print(f"Sending: {current_message}")
        sent_messages.append(current_message)


messages = ["Hello, how are you?", "Don't forget the meeting.", "Python is fun!"]
sent_messages = []

send_messages(messages, sent_messages)

print("\n--- Final Lists ---")
print("Messages:", messages)
print("Sent messages:", sent_messages)
