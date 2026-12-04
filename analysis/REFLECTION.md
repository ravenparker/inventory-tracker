# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

## Assumptions (Question, Assumption, Risk)

> **Instructions (delete before your final push):** list at least 2
> things your stakeholder didn't say that your code still had to decide,
> such as what counts as "low stock." For each one, fill in:
> **Question:** what wasn't specified? **Assumption:** what did you
> decide? **Risk:** what goes wrong if the assumption is wrong, and how
> would you check it?

1. Assumption 1
   - **Question:** What counts as low stock?
   - **Assumption:** This may vary if it's a single-use case item or not. If single-use case, such as medicines or bandages, a larger number may be considered "low stock" compared to non-disposable.
   - **Risk:** Some items might listed under categories that are disposable when they shouldn't be and vice versa.
2. Assumption 2
   - **Question:** When counting items, is it counting a pack/set of them or a singular object? (For example, if there's 12 of acetaminophen 200mg, is that 12 pills or 12 bottles of 200mg pills?)
   - **Assumption:** Since these are items in storage, we can assume items are in bulk, so 12 of acetaminophen 200mg would be 12 _bottles_ of it.
   - **Risk:** If anything is stored separately or outside of boxes, it may be significantly low stock since it's not stored in bulk.

## The 3+ edge cases you found and handled

> **Instructions (delete before your final push):** for each one, give
> the exact line from your data file, what was wrong with it, and what
> your code does about it. Say whether it skips the line or fixes it. See
> `data/SOURCE.md` for the full list of edge-case types. You need at
> least 3 different types.

1. Number not an integer for amount (147). Line skipped with log "five is not a number." Same with line 155.
2. Attempted to remove an item that doesn't exist or there's not enough of (221). Line ran with log "Nonexistent Item Nobody Ever Added not found"
3. Search missing item to look for (383). Line skipped with log "search cannot be empty."
4. Command not in uppercase (283). Command converted to uppercase and ran.
5. Command misspelled (328). Line skipped with log "invalid command."
6. Too many fields for relevant command (358). Line skipped with log "wrong field count." Same with line 374.

## Function scope

A variable created inside a function doesn't change a variable with the same name somewhere else in the script because of scope. A variable in a function is limited to that function and cannot be changed by anything outside of it. Variables outside of functions can be used by anything within your code, as they're accessible globally. Functions can change global variable values, but anything outside of a function cannot change a variable within a function. Some functions could break or some values could end up being wrong if a variable shares the same name as another variable within a function if all variables were visible everywhere within your code.

## Search complexity: linear scan vs. dict lookup

The data structure holding my items is a dict keyed by name. The function `find_item()` defines a key as a name with its whitespaces removed and in lowercase. This way, searches will have consistent casing and shouldn't create any mix-ups with pulling an item from the dict. On average, the time complexity of my search is O(1), or constant time, which would not change the function's runtime if the inventory grew from 25 items to 10,000.

## AI-assisted edge-case discovery

> **Instructions (delete before your final push):** your data file has
> more edge cases than the 3 you need, and real business data has
> problems nobody planted on purpose. In 1-2 sentences each: what prompt
> would you give an AI assistant to help you think of more kinds of bad
> or unexpected input than you found by hand? How would you check its
> suggestions before trusting them? Name a specific check, not "I'd be
> careful."

The prompt I would give an AI assistant to help find bad or unexpected inputs is, "given the following, what are some potential ways an input could be bad or unexpected, and what are some edge cases that might be missed?" I would then provide an example of the data that should get passed through (in this case "ADD, item_name, amount, category", "REMOVE, item_name, amount", and "SEARCH, item_name") and either provide the function I'm using or provide pseudo-code of how it should work. I'd then check its suggestions by double-checking for errors instead of using it right away, then implementing what works, testing it, and making any necessary adjustments to ensure it works as intended or accounts for things that I may think of aside from what the AI suggested.

## One real AI prompt, checked

Prompt:

```text
Give a recommendation for catching some edge cases that may be missed by the following function, given the following class:

`class Supply`

`def validate_lines()`

(The above function and class were fully copy-pasted into the prompt.)
```

- **Technique:** Edge cases
- **What came back:** I would recommend adding a validation check to ensure that the supplied category exists as a key in CATEGORY_THRESHOLDS.

Add the following check in the ADD case after unpacking the fields:

```python
if category not in CATEGORY_THRESHOLDS:
    return False, f"invalid category: {category}"```
Reasoning: Although the docstring specifies that category must be a string, it does not guarantee that the supplied string corresponds to a recognized category. Without this check, an unrecognized category could be accepted and potentially cause issues later when attempting to retrieve its associated threshold from CATEGORY_THRESHOLDS.

- **How I checked it:** ```python
print(validate_line("ADD, Acetaminophen, 4, Medication"))
print(validate_line("ADD, Acetaminophen, 4, Medicine"))```
- **What the check showed:** ```bash
('ADD', 'Acetaminophen', 4, 'Medication')
(False, 'Medicine is not a valid category')```
