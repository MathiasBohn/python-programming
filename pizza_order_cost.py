# A super duper simple program to calculate the cost of a pizza order

# 1. Ask the user for inputs
pizza_size = input("Enter pizza size (small or large): ")
toppings = int(input("Enter number of extra toppings: "))
distance = int(input("Enter delivery distance in miles: "))

# 2. Calculate the base cost of the pizza
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    base_cost = 0
    print("We do not have that pizza size. Sorry, not sorry")

# 3. Calculate the cost of toppings
topping_cost = toppings * 1

# 4. Calculate the delivery fee
if distance == 0:
    delivery_fee = 0
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# 5. Calculate the total cost
total_cost = base_cost + topping_cost + delivery_fee

# 6. Display the result
print(f"The cost of your pizza order is: ${total_cost}")