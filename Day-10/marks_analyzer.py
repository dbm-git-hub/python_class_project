# Marks analyzer

# text = input("Marks with spaces: ")
# marks = []
# for part in text.split():
#     marks.append(int(part))
 
# average = round(sum(marks) / len(marks), 2)
# print(f"Students: {len(marks)}")
# print(f"Highest:  {max(marks)}")
# print(f"Lowest:   {min(marks)}")
# print(f"Total:    {sum(marks)}")
# print(f"Average:  {average}")
# print(sorted(marks, reverse=True))
# Marks with spaces: 67 45 92 78
# Students: 4  Highest: 92  Lowest: 45
# Total: 282  Average: 70.5
# [92, 78, 67, 45]

# 1. First method:
# passed = sum(1 for mark in marks if mark >= 40)
# print(f"Passed students: {passed}")

# 2. Second method:
# passed = 0
# for mark in marks:
#     if mark >= 40:
#         passed += 1
# print(f"Passed students: {passed}")

# 3. Third Method:
# passed_marks = [mark for mark in marks if mark >= 40]

# passed = len(passed_marks)

# print(f"Passed students: {passed}")

# 4. Fourth Method:
# passed = 0
# i = 0

# while i < len(marks):
#     if marks[i] >= 40:
#         passed += 1
#     i += 1

# print(f"Passed students: {passed}")


# if all(mark >= 40 for mark in marks):
#     print("Everyone passed!")