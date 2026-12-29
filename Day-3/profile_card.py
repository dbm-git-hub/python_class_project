# Student ID Card

name = input("Type your full name: ").strip().title()
birth_year = int(input("Type your birth year: "))
 
age = 2026 - birth_year
is_long_name = len(name) >= 10
is_short_name = len(name) < 10
 
print(f"NAME: {name.upper()}")
print(f"AGE: {age}")

print(f"IS LONG NAME: {is_long_name}")
print(f"IS SHORT NAME: {is_short_name}")