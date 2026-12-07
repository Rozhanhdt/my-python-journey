# 10-6. Addition
# Prompts for two numbers, adds them, and handles ValueError 
# if the user enters text instead of a number.

print("➕ Addition Program")
print("Enter two numbers and I'll add them together.")
print("(Type 'quit' at any time to exit)\n")

while True:
    first_number = input("First number: ")
    
    if first_number.lower() == 'quit':
        break
        
    second_number = input("Second number: ")
    
    if second_number.lower() == 'quit':
        break

    try:
        # تلاش برای تبدیل ورودی‌ها به عدد صحیح
        num1 = int(first_number)
        num2 = int(second_number)
        
        # اگر تبدیل موفق بود، جمع می‌کنیم
        result = num1 + num2
        print(f"✅ {num1} + {num2} = {result}\n")
        
    except ValueError:
        # اگر کاربر متن وارد کرده بود، این بخش اجرا می‌شود
        print("❌ Oops! It looks like you entered text instead of a number.")
        print("Please enter numerical values only.\n")
