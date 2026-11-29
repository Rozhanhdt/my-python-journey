from random import sample

pool = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "A", "B", "C", "D", "E")
my_ticket = [3, "B", 8, "E"]

attempts = 0
while True:
    attempts += 1
    draw = sample(pool, 4)
    if sorted(str(x) for x in draw) == sorted(str(x) for x in my_ticket):
        break

print(f"Your ticket {my_ticket} won after {attempts:,} draws!")
