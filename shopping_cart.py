# Build a shopping cart bill

cart = [
    ["Bread", 60, 2],
    ["Milk", 120, 1],
    ["Eggs", 15, 12],
    ["Tea", 30, 3]
]
 
name, price, qty = cart[0]
bread = price * qty
print(f"{name}: Rs. {bread}")   
 
name, price, qty = cart[1]
milk = price * qty
print(f"{name}: Rs. {milk}")     

name, price, qty = cart[2]
eggs = price * qty
print(f"{name}: Rs. {eggs}")     

name, price, qty = cart[3]
tea=price * qty
print(f"{name}: Rs. {tea}")

