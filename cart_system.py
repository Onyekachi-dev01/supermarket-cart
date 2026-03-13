
# List of banned item
banned_items = ["gun", "knife", "sword"]
cart = []

print("Welcome to Cletus Supermarket")
print("Type 'done' when you are done shopping.")

print()
while True:
    item = input("Add item to cart: ").lower()


    if item == "done":
        break

#Cheking the banned items
    if item in banned_items:
        print("Security Alert. This item is not allow.")
        break

    
#Adding of item to the cart
    cart.append(item)
    print("Item added successfully.")

print()
print("Final Cart Items: ")
for item in cart:
    print("-", item)

if item not in banned_items:
    print("Checkout sucessfully! ")


