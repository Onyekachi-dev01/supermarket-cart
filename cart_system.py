
# List of banned item
banned_items = ["gun", "knife", "sword"]
cart = []

print("Welcome to Cletus Supermarket")
print("Type 'done' when you are done shopping.")

while True:
    item = input("Add item to cart: ").lower()

    if item == "done":
        break

    if item in banned_items:
        print("Security Alert. This item is not allow.")
        break

    cart.append(item)
    print("Item added successfully.")
