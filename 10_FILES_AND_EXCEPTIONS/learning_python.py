# Read the entire file at once
print("=== Reading the entire file ===")
with open('learning_python.txt') as file_object:
    contents = file_object.read()
print(contents)

# Read line by line using a list
print("=== Reading line by line ===")
with open('learning_python.txt') as file_object:
    lines = file_object.readlines()

for line in lines:
    print(line.rstrip())
