#count = int(input("How many numbers do you want to enter? "))
result = int(input("Enter number 1:"))

for i in range(count-1):
    sign = input("Enter the operation (+, -, /, *): ")
    number = float(input(f"Enter number {i+2}: "))

    if sign == "+":
        result += number
    elif sign == "-":
        result -= number
    elif sign == "*":
        result *= number
    else:
        if sign == "/" and number == 0:
            number = float(input("Please enter another number. Division by 0 is not possible! "))
        else:
            result /= number

    
print(f"Your result is {result}.")