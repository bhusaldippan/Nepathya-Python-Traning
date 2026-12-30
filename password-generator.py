first_name = input("Enter your first name : ").strip().upper()
dob = input("Enter your birth year : ")
gen_password = first_name[:3] + "@" + dob[-2:]
print(gen_password)
