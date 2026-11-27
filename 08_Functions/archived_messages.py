# 8-11. Archived Messages
# Start with your work from Exercise 8-10. Call the function send_messages()
# with a copy of the list of messages. After calling the function, print both
# of your lists to show that the original list has retained its messages.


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

# Pass a copy of the list using slice [:]
send_messages(messages[:], sent_messages)

print("\n--- Final Lists ---")
print("Original messages (retained):", messages)
print("Sent messages:", sent_messages)
