
from models import Book, Magazine, DigitalMedia
from inventory import InventoryManager


inventory = InventoryManager()


# Sample Items
inventory.add_item(
    Book("B101", "Python Basics", 450, "Alok", 300)
)

inventory.add_item(
    Magazine("M101", "Tech Today", 150, 12)
)

inventory.add_item(
    DigitalMedia("D101", "Python Course", 500, "MP4")
)


while True:

    print("\n===== SMART INVENTORY SYSTEM =====")
    print("1. Display Inventory")
    print("2. Add Book")
    print("3. Checkout Item")
    print("4. Return Item")
    print("5. Inventory Summary")
    print("6. Audit Report")
    print("0. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            inventory.display_inventory()

        elif choice == "2":

            item_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            price = float(input("Enter Price: "))
            author = input("Enter Author: ")
            pages = int(input("Enter Pages: "))

            book = Book(
                item_id, title, price, author, pages
            )

            inventory.add_item(book)

        elif choice == "3":

            item_id = input("Enter Item ID: ")
            member = input("Enter Member Name: ")

            inventory.checkout_item(item_id, member)

        elif choice == "4":

            item_id = input("Enter Item ID: ")
            member = input("Enter Member Name: ")
            days = int(input("Enter Days: "))

            inventory.return_item(item_id, member, days)

        elif choice == "5":
            inventory.summary()

        elif choice == "6":
            inventory.audit_report()

        elif choice == "0":
            print("Thank you!")
            break

        else:
            print("Invalid Choice")

    except ValueError as error:
        print("Error:", error)
