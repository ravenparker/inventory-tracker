"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json
DATA_FILE = "../data/healthcare_transactions.txt"

CATEGORY_THRESHOLDS = {
    "PPE": 20,
    "Wound Care": 15,
    "Medication": 15,
    "Equipment": 10
}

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


def read_batch_file(filepath):
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns.
    """
    # TODO: implement
    with open(filepath) as f:
        lines = f.read().splitlines()
        # for line in f.read().splitlines():
            # lines.append(line)
            # print(line)
            
    return lines
# print(read_batch_file(DATA_FILE))

def validate_line(line):
    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    """
    All
    ADD: 4 fields - command (str), name (str), amount (int), category (str)
    REMOVE: 3 fields - command (str), name (str), amount (int)
    SEARCH: 3 fields - command (str), name (str)
    """
    fields = line.split(",")
    fields = [field.strip() for field in fields]
    command = fields[0]
    print(command)
    
    # Add
    if command == "ADD":
        if len(fields) != 4:
            return False, "wrong field count"
        try: 
            int(fields[2])
        except ValueError, f"{fields[2]} is not a number":
            return False 
    
    # Remove
    elif command == "REMOVE":
        if len(fields) != 3:
            return False, "wrong field count"
        try: 
            int(fields[2])
        except ValueError:
            return False, f"{fields[2]} is not a number" 
        try:
            fields[1] in CATEGORY_THRESHOLDS
        except KeyError: 
            return False, f"{fields[1]} is not a valid category"
    
    # Search
    else:
        if len(fields) != 2:
                return False, "wrong field count"
    
    # pass
print(validate_line("ADD,Compression Stockings,43,Wound Care"))
print(validate_line("REMOVE,Face Shields,9"))
print(validate_line("SEARCH,Digital Thermometers"))

def process_transactions(lines):
    """TODO: write your own docstring."""
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    # for line in lines:
        
    pass


def find_item(items, name):
    """TODO: write your own docstring."""
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


if __name__ == "__main__":
    lines = read_batch_file(DATA_FILE)
    items = process_transactions(lines)
    print_summary(items)
    export_to_json(items)
