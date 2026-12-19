#Build a to-do list

tasks = []
 
tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))
tasks.append(input("Task 4: "))
 

print(tasks)
print(f"You have {len(tasks)} tasks")
print(f"First job: {tasks[0]}")
print(f"Last job: {tasks[3]}")
 
number = int(input("Done with task: "))
done = tasks.pop(number - 1)

print(f"Completed: {done}")
print("Remaining tasks:", tasks)
