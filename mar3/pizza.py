# Pizza size
Pizzia_size = input("What size pizzia. Small or Large ")
if Pizzia_size == "Small":
    pizzia_cost = int(8)
else:
    pizzia_cost = int(12)
# Toppings
toppings = int(input("How many toppings?"))
topping_cost = toppings * 1
# Delivery distance
distance = float(input("How many miles are you away "))
if distance == 0:
    fee = 0
elif distance <= 5:
    fee = 2
else:
    fee = 2 + (distance - 5)
# Total
total_cost = pizzia_cost + fee + topping_cost
print(total_cost)