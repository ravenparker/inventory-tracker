# Health Clinic Inventory Tracker

This is a command line inventory tracker for Priya, a supply coordinator at a community health clinic, built using Python and containing a .txt and .json file, each containing inventory data and tracking any updates to said inventory.

## Business Scenario

Priya is a supply coordinator at a community health clinic. She wanted to track what items were running low, as it would be an issue if the clinic ran out of gauze or bandages. She also wanted to make note any changes made to their supplies and ensure that if any lines in their logs were incorrect, the lines were printed.

## What it Does

The script processes a supply transaction file. It validates all lines within the transaction file, checking for each command, item name, the amount, and command, ensuirng they're all formatted properly. Any valid transactions are then processed to either add new items to the clinic's inventory, increase existing stock amounts, remove existing item amounts from inventory if there's enough available, and checking current inventory levels. By the end, it creates a summary, one with all inventory items and their respective amounts, and makes an additional summary logging all low stock items after exporting the inventory list to a JSON file.

## Findings

*12 lines were skipped:* Each line skipped had a reasoning listed. Some had empty item names (Line skipped: SEARCH,, supply name cannot be empty), some REMOVE lines were skipped for attempting to reduce more than what was available (Amount will be negative if reduced by 4), some had an incorrect number of fields (Line skipped: REMOVE,Acetaminophen 500mg, wrong field count), a misspelled command (Line skipped: ADDD,Blood Pressure Cuffs,5,Equipment, invalid command), and any items not found (with REMOVE and SEARCH commands specifically) that were already in inventory were also skipped (Another Fake Item not found).

*Low Stock Items:* Blood Pressure Cuffs were logged as having 0 available by the end of the run. Elastic bandages were logged with 0 available by the end of the run. These are listed in an additional summary log labeled as "Low Stock Alerts" which is separate from the overall inventory summary logging all items (including the low stock ones).

## Key Decisions

*Class called `Supply`:* Contains `name` for the name of the item that should be tracked in the clinic's inventory, `amount` for how much of the supply of said named item is available, and `category` for the item's type.

*Assumptions:* My main assumptions with the inventory were regarding what would count as low stock, which I determined would vary by category. Equipment having sufficient stock would be a smaller number than medications, wound care, and especially disposable PPE. I also assumed that all items in stock are stored in bulk rather than individually, such as a box of latex gloves or a bottle of acetaminophen rather than a singular glove or singular pill.

*Search with Big-O:* Search time complexity is O(1), or constant time, since it uses a dict and can search by name instead of looping through the entire inventory.

## How to Run it

After pulling this repo, from the top folder, run:

```bash
python3 analysis/inventory.py
```

This will print a summary of all in stock items and another summary of low stock items in the terminal. It will also create an `inventory.json` file.

## Reflection

- Differences in using try/except blocks and conditional statements. `If` statements should be used for things that are predictable (like the number of lines in a field), whereas `try/except` blocks could be used for making conversions without crashing the entire program (in this case, with ensuring the `amount` field contains an integer and attempting to convert it to one if not).
- I have a way to log if an amount added or removed was zero or negative, but I don't have any checks to validate that, which is one thing I would improve on.
- Another thing I would improve is the category checker when validating an ADD line. Currently, it only checks if the category exists, but not if the category matches previously added items. For example, Acetaminophem 500mg exists under Medication, but there's nothing preventing it from being added to Equipment even if it _should_ be under Medication instead. Full reflection: analysis/REFLECTION.md
