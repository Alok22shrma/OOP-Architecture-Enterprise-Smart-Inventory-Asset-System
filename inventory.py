
from models import Book, Magazine, DigitalMedia


class InventoryManager:

    def __init__(self):
        self.items = {}
        self.audit_log = []

    # Add Item
    def add_item(self, item):

        if item.item_id in self.items:
            print("Item already exists")
            return

        self.items[item.item_id] = item
        self.audit_log.append(f"Added: {item.title}")

        print("Item added successfully")

    # Display Items
    def display_inventory(self):

        if not self.items:
            print("Inventory is empty")
            return

        print("\n----- INVENTORY -----")

        for item in self.items.values():
            print(item)
            print(item.display_metadata())

    # Checkout
    def checkout_item(self, item_id, member):

        item = self.items.get(item_id)

        if item is None:
            print("Item not found")
            return

        if item.borrowed:
            print("Already borrowed")
            return

        item.borrowed = True

        self.audit_log.append(
            f"{item.title} borrowed by {member}"
        )

        print("Checkout successful")

    # Return
    def return_item(self, item_id, member, days):

        item = self.items.get(item_id)

        if item is None:
            print("Item not found")
            return

        if not item.borrowed:
            print("Item was not borrowed")
            return

        fee = item.calculate_fee(days)

        item.borrowed = False

        self.audit_log.append(
            f"{item.title} returned by {member}"
        )

        print("Return successful")
        print("Total Fee: Rs.", fee)

    # Inventory Summary
    def summary(self):

        total = len(self.items)

        borrowed = sum(
            1 for item in self.items.values()
            if item.borrowed
        )

        print("Total Items:", total)
        print("Available:", total - borrowed)
        print("Borrowed:", borrowed)

    # Audit Report
    def audit_report(self):

        print("\n----- AUDIT REPORT -----")

        for record in self.audit_log:
            print(record)
