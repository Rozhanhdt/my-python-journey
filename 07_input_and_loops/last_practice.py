
# Part 1: Taking customer orders

sandwich_orders = []

print("Welcome to our Cafe!")
print("You can order sandwiches.")
print("Type 'done' when you finish ordering.")

while True:
    order = input("What sandwich would you like? ")

    if order == 'done':
        break

    sandwich_orders.append(order)

# Add unavailable sandwiches
sandwich_orders.append('pastrami')
sandwich_orders.append('pastrami')
sandwich_orders.append('pastrami')

# Part 2: Removing unavailable sandwiches

print("\nSorry! We have run out of pastrami.")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

# Part 3: Preparing orders

finished_sandwiches = []

while sandwich_orders:
    current_order = sandwich_orders.pop(0)

    print(f"I made your {current_order} sandwich.")

    finished_sandwiches.append(current_order)

# Part 4: Showing finished orders

print("\nAll sandwiches have been made:")

for sandwich in finished_sandwiches:
    print(sandwich)

# Part 5: Customer poll

poll_results = []

print("\n--- Customer Poll ---")

while True:
    answer = input(
        "If you could add one sandwich to our menu, "
        "what would it be? "
        "(Type 'quit' to finish): "
    )

    if answer == 'quit':
        break

    poll_results.append(answer)

# Part 6: Printing poll results

print("\n--- Poll Results ---")

for suggestion in poll_results:
    print(suggestion)
