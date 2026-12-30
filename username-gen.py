full_name = input("Enter your full name : ")
username = full_name.strip().lower().replace(" ", "_")
print(f"Original Name : {full_name}\nGenerated Username : {username}")