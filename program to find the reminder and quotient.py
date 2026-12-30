num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))

if num2 == 0 :
    print("Number 2 should not be 0 \n Reenter the Number.", end="    ")
    num2 = num1 = int(input())

reminder = num1 % num2
quotient = num1 / num2
print(f"Reminder is : {reminder} \n Quotient is : {quotient}")
