import os
import json

class Item:
    def __init__(self, item_id, item_name, category, location_found, status="Unclaimed"):
        self.item_id = item_id
        self.item_name = item_name
        self.category = category
        self.location_found = location_found
        self.status = status

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "item_name": self.item_name,
            "category": self.category,
            "location_found": self.location_found,
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        return Item(
            data["item_id"],
            data["item_name"],
            data["category"],
            data["location_found"],
            data["status"]
        )

class ItemManager:
    def __init__(self, filename="items.json"):
        self.filename = filename
        self.items = []
        self.load_items()

    def load_items(self):
        if not os.path.exists(self.filename):
            self.items = []
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.items = [Item.from_dict(item) for item in data]
        except (json.JSONDecodeError, FileNotFoundError):
            self.items = []

    def save_items(self):
        with open(self.filename, "w") as file:
            json.dump([item.to_dict() for item in self.items], file, indent=4)

    def add_item(self, item):
        self.items.append(item)
        self.save_items()

    def delete_item(self, item):
        for item in self.items:
            if item.item_id == item.item_id:
                self.items.remove(item)
                self.save_items()

    def update_status(self, item_id, new_status):
        for item in self.items:
            if item.item_id == item_id:
                item.status = new_status
                self.save_items()
                return True
        return False

    def search_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                print(f"""
                Item ID: {item.item_id}
                Name: {item.item_name}
                Category: {item.category}
                Location Found: {item.location_found}
                Status: {item.status}
                ---------------------------
                """)

    def display_items(self):
        if not self.items:
            print("No items found.")
            return

        for item in self.items:
            print(f"""
Item ID: {item.item_id}
Name: {item.item_name}
Category: {item.category}
Location Found: {item.location_found}
Status: {item.status}
---------------------------
""")

