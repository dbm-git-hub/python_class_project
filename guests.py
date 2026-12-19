# Tihar party guest list

ram = input("Ram's guests: ").split(",")
sita = input("Sita's guests: ").split(",")
 
ram = set(ram)
sita = set(sita)
 
# print("On both lists:", sorted(ram & sita))
# print("All guests:", sorted(ram | sita))
# print("Total:", len(ram | sita))


# 1. Only Ram invited
print("Only Ram invited:", sorted(ram - sita))

# 2. Check Hari
print("Hari in Ram's list:", "Hari" in ram)

# 3. Add and discard guests
ram.add("Krishna")
ram.discard("Hari")
print("Updated Ram's list:", sorted(ram))
