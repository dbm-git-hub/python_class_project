#print a shop bill

item     = input("Item name: ")
price    = float(input("Price: "))
quantity = float(input("Quantity: "))
 
subtotal = price * quantity

add_vat=round(subtotal*1.13,2)


print("----- BILL -----")
print(f"{item} x {quantity}")
print(f"{add_vat}")
