user_input = int(input("Enter 3 digit number : "))
total = 0
while user_input > 0 :
    digit = user_input % 10
    total += digit
    user_input = user_input // 10

print("Sum of digits : ", total)