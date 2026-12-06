# 10-5. Guest Book
# A while loop that prompts users for their name, collects all names,
# and writes them to guest_book.txt (each on a new line)

print("📖 Welcome to the Guest Book!")
print("Enter 'quit' to exit.\n")

with open('guest_book.txt', 'w', encoding='utf-8') as file:
    while True:
        name = input("Please enter your name: ")
        
        if name.lower() == 'quit':
            break
        
        if name.strip():  # Prevent empty names
            file.write(name + '\n')
            print(f"✅ '{name}' added to guest book.\n")

print("\n🎉 All names have been saved to guest_book.txt")
