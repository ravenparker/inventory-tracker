# Health Clinic Inventory Tracker

This is an inventory tracker for Priya, a supply coordinator at a community health clinic, built using Python and containing a .txt and .json file, each containing inventory data and tracking any updates to said inventory.

## Business Scenario

Priya is a supply coordinator at a community health clinic. She wanted to track what items were running low, as it would be an issue if the clinic ran out of gauze or bandages. She also wanted to make note any changes made to their supplies and ensure that if any lines in their logs were incorrect, the lines were printed.

## What it Does



## Findings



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

**Replace this README before submitting your final project with:**

- **Title and one-line summary:** what you built and for whom.
- **Business scenario:** your stakeholder, their problem, and why it
  matters.
- **What it does:** what your script does with the transaction file.
- **Findings:** what your real run showed, such as how many lines were
  skipped and why, and which items are low on stock.
- **Key decisions:** your class attributes and why, your main assumption,
  and your search approach with its Big-O.
- **How to run it:** the exact command.
- **Reflection:** 2-3 bullets on what you learned and what you'd improve,
  linking to `analysis/REFLECTION.md`.

Write it for an employer who has never seen this assignment.

---

## Before you submit

Your final repo is for employers, not for school. Before your final push:

- **Delete `CHECKLIST_RUBRIC.md` and `PROJECT_OVERVIEW.md`.** They're school-facing and stay in the LMS.
- **Delete every Instructions (delete before your final push) block and
  every `_TODO_` in `starter/REFLECTION.md`.** Keep the headings and your
  answers.
- **Rename the `starter` folder to `analysis`:**

  ```bash
  git mv starter analysis
  ```

  Then run it with `python3 analysis/inventory.py`.
- Replace this README with your own, using the sections at the top.
