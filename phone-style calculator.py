# Phoe-style calculator

num1 = float(input("Type your first number: "))
num2 = float(input("Type your second number: "))
 
print("Choose any one option form below.")
print("1. Add  2. Subtract  3. Multiply  4. Divide")
choice = input("Choose : ")
 
match choice:
    case "1":
        print(num1 + num2)
    case "2":
        print(num1 - num2)
    case "3":
        print(num1 * num2)
    case "4":
        print(num1 / num2)
    case _:
        print("You choose out of options.")
