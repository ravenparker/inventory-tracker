
import json
DATA_FILE = "data/healthcare_transactions.txt"

CATEGORY_THRESHOLDS = {
    "PPE": 20,
    "Wound Care": 15,
    "Medication": 15,
    "Equipment": 10
}

VALID_COMMANDS = ["ADD", "REMOVE", "SEARCH"]

class Supply:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount 
        self.category = category
    
    def is_low_stock(self):
        """Check if medical supplies are low in stock. May vary depending on type."""
        # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        low = CATEGORY_THRESHOLDS.get(self.category, 10)
        if self.amount < low: 
            return True, f"Low stock: {self.name} has {self.amount} available"
        else: 
            return False, f"{self.name} has {self.amount} available"
    
    def add_stock(self, qty): 
        if qty <= 0: 
            return False, "Amount must be a positive number"
        self.amount += qty
        return True, f"{self.name} now has {self.amount} available"
    
    def reduce_stock(self, qty):
        if qty <= 0:
            return False, "Amount cannot be zero or negative"
        if self.amount < qty: 
            return False, f"Amount will be negative if reduced by {qty}"
        self.amount -= qty
        return True, f"{self.name} now has {self.amount} available"



def read_batch_file(filepath):
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. 
    """
    
    with open(filepath) as f:
        lines = f.read().splitlines()
        
    return lines


def validate_line(line):
    """
    Log any lines that are incorrectly written and print a relevant
    error with reasoning(s).
    
    Valid lines:
    ADD: 4 fields - command (str: "ADD"), name (str), amount (positive non-zero
    int), category (str = key in CATEGORY_THRESHOLDS)
    REMOVE: 3 fields - command (str: "REMOVE"), name (str), amount (positive
    non-zero int)
    SEARCH: 3 fields - command (str: "SEARCH"), name (str)
    """
    fields = [field.strip() for field in line.strip().split(",")]
    command = fields[0].upper()
    
    if command not in VALID_COMMANDS:
        return False, "invalid command"
    
    # Add
    if command == "ADD":
        if len(fields) != 4:
            return False, "wrong field count"
        command, name, amount, category = fields
        if not name: 
            return False, "supply name cannot be empty"
        if category not in CATEGORY_THRESHOLDS:
            return False, f"{category} is not a valid category"
        try: 
            amount = int(fields[2])
        except ValueError:
            return False, f"{fields[2]} is not a number"
        return (command, name, amount, category)
    
    # Remove
    elif command == "REMOVE":
        if len(fields) != 3:
            return False, "wrong field count"
        name = fields[1]
        if not name: 
            return False, "supply name cannot be empty"
        try: 
            amount = int(fields[2])
        except ValueError:
            return False, f"{fields[2]} is not a number" 
        return (command, name, amount, None)
    
    # Search
    else:
        if len(fields) != 2:
            return False, "wrong field count"
        name = fields[1]
        if not name:
            return False, "supply name cannot be empty"
        return (command, name, None, None)


def process_transactions(lines):
    """
    Process all functions based on a given command (add, remove, search).
    Add supplies that are missing, otherwise increment their amounts.
    Remove supplies that are available, unless they'll be in the negatives.
    Search for the name of a supply and list how many are available.
    """
    
    inventory = {}
    
    for line in lines: 
        item = validate_line(line)
        
        if item[0] is False:
            print(f"Line skipped: {line}, {item[1]}")
            continue
        
        command, name, amount, category = item
        
        # Add
        if command == "ADD":
            if name in inventory:      
                ok, message = inventory[name].add_stock(amount)
                print(message)
            else:
                inventory[name] = Supply(name, amount, category)
                print(f"Added {name}: {amount} ({category})")
        
        # Remove
        elif command == "REMOVE":
            if name not in inventory:
                print(f"{name} not found")
                continue
            
            ok, message = inventory[name].reduce_stock(amount)
            print(message)
        
        # Search
        elif command == "SEARCH":
            if name not in inventory:
                print(f"{name} not found")
                continue
            print(f"{name}: {inventory[name].amount} available")
    
    return inventory


def find_item(items, name):
    """
    Return a matching Supply object from `items`, otherwise return None
    """
    key = name.strip().lower()
    return items.get(key)


def export_to_json(items, filepath="inventory.json"):
    """Convert inventory items into a formatted JSON file"""
    
    inv = [
        {
            "name": item.name,
            "amount": item.amount,
            "category": item.category
        }
        for item in items.values()
    ]
    
    with open(filepath, "w") as f:
        json.dump(inv, f)
    


def print_summary(items):
    """Display all items, along with a separate low-stock list by category"""
    if not items:
        print("No items in inventory")
    
    low_stock = {} 
    
    
    print("\n===== INVENTORY SUMMARY =====")
    print("\nAll Available Supplies:")
    
    for item in items.values():
        print(f"  - {item.name}: {item.amount} available")
        
        is_low, message = item.is_low_stock()
        
        if is_low:
            if item.category not in low_stock: 
                low_stock[item.category] = []
            low_stock[item.category].append(message)
    
    
    print("\n===== LOW STOCK ALERTS =====")
    if not low_stock:
        print("No supplies are currently low in stock")
    else: 
        for category, supplies in low_stock.items():
            print(f"\n{category}:")
            for supply in supplies:
                print(f"  - {supply}")


if __name__ == "__main__":
    lines = read_batch_file(DATA_FILE)
    items = process_transactions(lines)
    print_summary(items)
    export_to_json(items)
