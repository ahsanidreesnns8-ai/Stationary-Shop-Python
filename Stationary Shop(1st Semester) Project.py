import time
from datetime import datetime

print("Loading...")
for i in range(7):
    print("--", end="\t")
    time.sleep(0.3)
print("\nWelcome To Our Stationary Shop\n")

user_name = input("Enter your name: ")
user_ph = input("Enter your phone number: ")
user_address = input("Enter your address: ")

current_datetime = datetime.now()
bill_date = current_datetime.strftime("%d-%m-%Y")
bill_time = current_datetime.strftime("%I:%M:%p")

book_shop = {
    "notebook": 120,
    "spiral notebook": 180,
    "textbook": 500,
    "story book": 300,
    "dictionary": 450,
    "register": 200,
    "drawing book": 100,
    "graph book": 90,
    "rough notebook": 80,
    "sticky notes": 90,

    "pen": 50,
    "ball pen": 40,
    "gel pen": 60,
    "fountain pen": 250,
    "pencil": 20,
    "mechanical pencil": 150,
    "eraser": 10,
    "sharpener": 15,
    "ruler": 30,
    "scale steel": 80,

    "geometry box": 250,
    "compass": 70,
    "protractor": 40,
    "divider": 50,
    "set squares": 60,

    "highlighter": 60,
    "marker": 40,
    "whiteboard marker": 80,
    "permanent marker": 90,

    "sketch pens": 150,
    "color pencils": 200,
    "water colors": 220,
    "oil pastels": 180,
    "crayons": 180,
    "paint brush set": 160,

    "calculator": 1200,
    "scientific calculator": 2200,

    "school bag": 1500,
    "college backpack": 2200,
    "lunch box": 400,
    "water bottle": 300,

    "file folder": 150,
    "document file": 120,
    "clip board": 130,
    "exam pad": 100,

    "stapler": 220,
    "staples": 50,
    "paper clips": 40,
    "binder clips": 70,

    "glue stick": 70,
    "liquid glue": 90,
    "scissors": 180,
    "tape": 60,

    "correction pen": 80,
    "correction tape": 120,

    "desk organizer": 350,
    "pen stand": 200,
    "table calendar": 250,
    "wall calendar": 300
}

company_account_number = 1234500
items_list = list(book_shop.items())

print("\n===== AVAILABLE ITEMS =====")
for i, (item, price) in enumerate(items_list, start=1):
    print(f"{i}. {item.title():25} = {price} Rs")
    time.sleep(0.1)

cart = []
total_price = 0
count = 0

while True:
    choice = input("\nEnter item number to buy (0 to stop): ")

    if not choice.isdigit():
        print("❌ Enter valid number!")
        continue

    choice = int(choice)

    if choice == 0:
        break

    if 1 <= choice <= len(items_list):
        qty = input("Enter quantity: ")
        if not qty.isdigit() or int(qty) <= 0:
            print("❌ Invalid quantity!")
            continue

        qty = int(qty)
        item_name, item_price = items_list[choice - 1]
        subtotal = item_price * qty

        cart.append((item_name, item_price, qty, subtotal))
        total_price += subtotal
        count += qty

        print(f"✅ {qty} x {item_name} added to cart.")
    else:
        print("❌ Item not available!")

while cart:
    remove_choice = input("\nDo you want to remove any item from cart? (Y/N): ").upper()

    if remove_choice == 'N':
        break

    elif remove_choice == 'Y':
        print("\n--- CART ITEMS ---")
        for i, (item, price, qty, sub) in enumerate(cart, start=1):
            print(f"{i}. {item} | Qty: {qty} | Total: {sub} Rs")

        remove_item = input("Enter item number to remove (0 to cancel): ")

        if not remove_item.isdigit():
            print("❌ Invalid input!")
            continue

        remove_item = int(remove_item)

        if remove_item == 0:
            break

        if 1 <= remove_item <= len(cart):
            item_name, item_price, qty, sub = cart.pop(remove_item - 1)
            total_price -= sub
            count -= qty
            print(f"✅ {item_name} removed from cart.")
        else:
            print("❌ Invalid item number!")
    else:
        print("❌ Enter Y or N only!")

discount = total_price * 0.10
final_price = total_price - discount

print("\n===== PAYMENT METHOD =====")
payment = input("Cash or Online (cash/online): ").lower()

if payment == "cash":
    while True:
        cash = input("Enter cash amount: ")
        if cash.isdigit():
            cash = int(cash)
            if cash >= final_price:
                print(f"Change Returned: {cash - int(final_price)} Rs")
                break
            else:
                print(f"❌ Need {int(final_price - cash)} Rs more")
        else:
            print("❌ Invalid amount!")

elif payment == "online":
    print(f"\nTransfer to Account Number: {company_account_number}")
    input("Press Enter after payment...")
    print("✅ Payment Successful")

else:
    print("❌ Invalid payment option")

print("\n" + "="*55)
print("        🧾 STATIONARY SHOP BILL 🧾")
print("="*55)
print(f"Date          : {bill_date}")
print(f"Time          : {bill_time}")
print("-"*55)
print(f"Customer Name : {user_name}")
print(f"Phone Number  : {user_ph}")
print(f"Address       : {user_address}")
print("-"*55)
print(f"{'Item':25}{'Qty':>5}{'Price':>8}{'Total':>10}")
print("-"*55)

for item, price, qty, sub in cart:
    print(f"{item:25}{qty:>5}{price:>8}{sub:>10}")

print("-"*55)
print(f"{'Total Amount':30}: {total_price} Rs")
print(f"{'Discount (10%)':30}: {int(discount)} Rs")
print(f"{'Final Payable':30}: {int(final_price)} Rs")
print(f"{'Total Items':30}: {count}")
print("="*55)
print("🙏 Thank you for shopping with us 🙏")

#%%