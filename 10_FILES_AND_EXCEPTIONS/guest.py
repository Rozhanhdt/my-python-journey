# 10-4. Guest
# Program that prompts the user for their name and writes it to guest.txt

name = input("Please enter your name: ")

with open('guest.txt', 'w', encoding='utf-8') as file:
    file.write(name)

print(f"✅ Your name '{name}' has been saved to guest.txt")
