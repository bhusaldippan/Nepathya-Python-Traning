userInput = int(input("Enter the total Seconds : "))

hours = userInput // 3600
temp = userInput % 3600
minute = temp // 60
seconds = temp % 60

print(f"""
        Total Hours : {hours}
        Total Minutes : {minute}
        Total Seconds : {seconds}""")