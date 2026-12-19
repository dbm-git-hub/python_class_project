# Student ID card

# name = input("Name: ")
# age = input("Age: ")
# city = input("City: ")
 
# card = (name, age, city)    # packing
# n, a, c = card              # unpacking
 
# print("====== ID CARD ======")
# print(f"Name : {n}")
# print(f"Age  : {a}")
# print(f"City : {c}")


# Your turn: max, min and sum of marks

marks = (70, 85, 90)
average_marks=round(sum(marks)/len(marks),2)
print(f"Total marks:",sum(marks))
print(f"Minimun marks:",min(marks))
print(f"Maximun marks:",max(marks))
print(f"Average marks:",average_marks)


# Your turn: change the city (list trick)

city=["kathmandu", "pokhara", "birgunj", "dhangadhi", "nepalgunj"]
print(tuple(city))
city=("kathmandu", "pokhara", "birgunj", "dhangadhi", "nepalgunj")
print(list(city))