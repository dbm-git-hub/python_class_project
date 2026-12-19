# Marks analyzer

text = input("Marks with spaces: ")
marks = []
for part in text.split():
    marks.append(int(part))
 
average = round(sum(marks) / len(marks), 2)
print(f"Students: {len(marks)}")
print(f"Highest:  {max(marks)}")
print(f"Lowest:   {min(marks)}")
print(f"Total:    {sum(marks)}")
print(f"Average:  {average}")
print(sorted(marks, reverse=True))
# Marks with spaces: 67 45 92 78
# Students: 4  Highest: 92  Lowest: 45
# Total: 282  Average: 70.5
# [92, 78, 67, 45]


passed = sum(1 for mark in marks if mark >= 40)
print(f"Passed students: {passed}")

if all(mark >= 40 for mark in marks):
    print("Everyone passed!")