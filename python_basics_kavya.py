name = str(input("Enter the name: "))
age = int(input("Enter the age: "))
height = float(input("Enter the height in meters: "))
# is_student = bool(input("Are you a student(yes/no): ")) created using bool keyword but as it take any value, not using it
is_student = input("Are you a student?(yes/no): ").lower() == "yes"
print(f"Name: {name}, Age: {age}, Height: {height}, Student: {is_student}")
year = 12
day = 365
print(f"Age in months: {age * year} months")
print(f"Age in days: {age * day} days")
print(f"Reminder: {age % 7}")
print(f"Age raised to the power of 2: {age ** 2}")