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

1. Number not an integer for amount
2. Attempted to remove an item that doesn't exist or there's not enough of
3. Search missing item to look for
4. Command not in uppercase

## Function scope

> **Instructions (delete before your final push):** in your own words,
> why doesn't a variable created inside one of your functions change a
> variable with the same name somewhere else in the script? What would
> break if every variable were visible everywhere?

A variable created inside a function doesn't change a variable with the same name somewhere else in the script because of scope. A variable in a function is limited to that function and cannot be changed by anything outside of it. Variables outside of functions can be used by anything within your code, as they're accessible globally. Functions can change global variable values, but anything outside of a function cannot change a variable within a function.

## Search complexity: linear scan vs. dict lookup

> **Instructions (delete before your final push):** which data structure
> holds your items (a list, a dict keyed by name, or something else)? How
> does `find_item` look an item up by name? Label your `find_item`'s time
> complexity: O(n) for a linear scan, or O(1) on average for a dict
> lookup. Then explain, using your own code, what happens to
> `find_item`'s runtime if the inventory grows from about 25 items to
> 10,000.

_TODO_

## AI-assisted edge-case discovery

> **Instructions (delete before your final push):** your data file has
> more edge cases than the 3 you need, and real business data has
> problems nobody planted on purpose. In 1-2 sentences each: what prompt
> would you give an AI assistant to help you think of more kinds of bad
> or unexpected input than you found by hand? How would you check its
> suggestions before trusting them? Name a specific check, not "I'd be
> careful."

_TODO_

## One real AI prompt, checked

> **Instructions (delete before your final push):** paste one prompt you
> actually used with an AI during this sprint, word for word, in the box
> below. Then fill in the four lines under it:
>
> - **Technique:** which technique(s) it uses (Task / Context / Evidence /
>   Output, one-shot, XML tags, plan mode, tests and edge cases), and
>   where each one shows up in the prompt.
> - **What came back:** the AI's answer, trimmed but not reworded.
> - **How I checked it:** one concrete check you ran yourself: a case you
>   worked by hand, a test you wrote, or re-running your code on your
>   data file.
> - **What the check showed:** was the answer right, partly right, or
>   wrong? What did you keep, change or throw out?
>
> Didn't use AI? Write the prompt you would have used, label it "not
> sent", and run the same check on your own code instead.

```text
(paste your prompt here)
```

- **Technique:** _TODO_
- **What came back:** _TODO_
- **How I checked it:** _TODO_
- **What the check showed:** _TODO_
