details = "NAME:John Smith|AGE:22|COURSE:BSc CSIT|COLLEGE:ABC College"
parts = details.split("|")
name = parts[0].split(":")[1].upper()
age = parts[1].split(":")[1]
course = parts[2].split(":")[1].lower()
college = parts[3].split(":")[1]

print(f"Name: {name}\nAge: {age}\nCourse: {course}\nCollege: {college}")