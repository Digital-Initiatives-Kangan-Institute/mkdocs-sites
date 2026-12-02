# Week 4: Functions, scope, data structures and strings

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Watch the short videos on functions and scope; skim the Python data structures tutorial |
| 2. Live workshop | 60 min | Live online (recorded) | Refactoring a messy script into functions; choosing the right data structure; string clean-up demo |
| 3. Learn & practise | 100 min | Self-paced | Lessons 4.1–4.6 with "Try it" exercises |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 4: functions, a list of dictionaries, category totals, search |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, logbook entry, forum post. AT2 is released this week. |

Last week your Expense Tracker gained a menu loop, input validation and a debugging session. It works, but everything sits in one long block of code, and the only data it remembers is a list of numbers. This week you'll fix both problems. You'll split the program into **functions** and store each expense as a proper **record**. You'll also use **string** methods to keep your data clean and your output readable.

## Learning outcomes

By the end of this week you will be able to:

- Explain the role of user-defined functions and write functions with parameters, return values and default parameters
- Break a program into smaller functions (functional decomposition), including a `main()` function
- Write functions in pseudocode and desk check them
- Explain local and global scope, and create correctly scoped variables by passing data in and out of functions
- Describe lists, tuples, dictionaries and sets, and choose the right one for a job
- Use a list of dictionaries to store records
- Include data structures in pseudocode and desk check them
- Manipulate strings using concatenation, formatting, slicing, `len()`, case methods, `strip()`, `split()`/`join()`, searching and `replace()`
- Explain how string handling affects data quality and presentation

## Assessment links

| Code | What it means | Where you practise it this week |
|---|---|---|
| C11 | Create and use correctly scoped variables in your script | Lesson 4.3; project step 4 (no global variables except constants) |
| C14 | Correctly create and use at least two data structures | Lessons 4.4–4.5; project step 4 (list of dictionaries, totals dictionary, categories set) |
| C16 | Use string (item) manipulation correctly | Lesson 4.6; project step 4 (cleaning input, search, formatted output) |
| C03, C04 | Pseudocode with desk checks | Lessons 4.2 and 4.5 (functions and data structures in pseudocode) |
| C07 | Apply programming standards and guidelines | The organisational rule: a one-line description under every function definition |
| C09 | Use comments consistently | Docstrings on every function in the project |
| Q13 | Describe two basic data structures in Python | Lesson 4.4 comparison table. Add it to your logbook. |

> **Assessment link:** AT2 (Short Answer) opens this week. You can now answer the questions on data types, operators, variables, expressions, syntax rules, constructs and data structures. Start a draft now rather than leaving it to Week 6.

## Prepare (before the live workshop)

Spend about 20 minutes on these. You don't need to take detailed notes. Just get a feel for the ideas so the workshop makes sense.

1. Watch: [Python functions (video)](https://youtu.be/89cGQjB5R4M?si=hKQJNqriKNB9HIJA)
2. Watch: [Python variable scope (video)](https://youtu.be/38uGbVYICwg?si=5hJqkldguzY_W59v)
3. Watch: [Python data structures – lists, tuples, sets, dictionaries (video)](https://youtu.be/gOMW_n2-2Mw?si=ihsaE1Ouk7DIEpBI)
4. Skim: [W3Schools – Python functions](https://www.w3schools.com/python/python_functions.asp) and [W3Schools – Python scope](https://www.w3schools.com/python/python_scope.asp)

Bring your Week 3 `expense_tracker.py` to the workshop. We'll refactor a similar script live.

## Live workshop plan (60 minutes)

| Time | Activity | Who |
|---|---|---|
| 0:00–0:05 | Welcome, Week 3 wins and blockers, AT2 release | Teacher |
| 0:05–0:20 | Demo: take a 40-line "everything in one block" script and pull out three functions. Show parameters, return values and `main()`. | Teacher codes, students follow along |
| 0:20–0:30 | Scope puzzle: predict the output of four short snippets (poll), then run them | Whole class |
| 0:30–0:45 | Breakout rooms: "Which data structure?". Match 6 workplace scenarios to list, tuple, dictionary or set and justify each choice. | Small groups, then report back |
| 0:45–0:55 | Demo: cleaning messy staff data with `strip()`, `title()`, `split()`, slicing and f-strings | Teacher |
| 0:55–1:00 | Project step 4 walkthrough, questions, drop-in reminder | Teacher |

## Lessons

### Lesson 4.1 What functions are and why we use them

A **function** is a named block of code that does one job. You've already used plenty of built-in functions: `print()`, `input()`, `len()`, `round()`. This week you'll write your own. These are called **user-defined functions**.

Why bother? Think about a workplace procedure manual. Instead of writing out "how to lodge a taxi receipt" in full every time it comes up, the manual says "follow procedure 4.2". Functions do the same thing for code:

- **Reuse:** write the logic once, call it as many times as you like.
- **Readability:** `total_incl_gst(expenses)` tells you what's happening far faster than six lines of arithmetic.
- **Testing:** you can check one small function on its own. You'll do exactly that with unit tests in Week 6.
- **Teamwork:** different people can work on different functions.

**Defining and calling a function**

```python
GST_RATE = 0.10


def add_gst(amount):
    """Return the amount with GST added."""
    return amount * (1 + GST_RATE)


print(add_gst(100))
print(round(add_gst(59.90), 2))
```

Here are the parts:

| Part | Example | Meaning |
|---|---|---|
| Keyword | `def` | "I'm defining a function" |
| Name | `add_gst` | Lowercase with underscores (PEP 8). Name it with a verb that describes what it does. |
| Parameter | `amount` | A variable that receives a value when the function is called |
| Colon and indent | `:` then 4 spaces | Everything indented belongs to the function |
| Docstring | `"""Return the amount with GST added."""` | A one-line description of the function's purpose |
| `return` | `return amount * (1 + GST_RATE)` | Sends a value back to whoever called the function |
| Call | `add_gst(100)` | Runs the function. `100` is the **argument**. |

> **Assessment link:** The organisational style guide (Appendix A in the AT1 brief) requires a short one-line description of the purpose of every function, written directly under the `def` line. A docstring like the one above does that. Do it every time, starting now, so it's a habit by assessment day.

**Parameters vs arguments.** A *parameter* is the name in the definition (`amount`). An *argument* is the actual value you pass in (`100`). People often mix the two up, and that's fine in conversation, but it's good to know the difference.

**Return values vs printing**

This is the most common beginner confusion. `print()` *shows* a value on screen. `return` *hands the value back* so the rest of your program can use it.

```python
def print_receipt_line(description, amount):
    """Print one formatted receipt line (no return value)."""
    print(f"{description:<20} ${amount:>8,.2f}")


result = print_receipt_line("Printer paper", 18)
print(result)   # None
```

A function without a `return` statement gives back `None`. Rule of thumb: **calculating functions should return; display functions can print.** Keep the two jobs separate. A function that calculates the total *and* prints it can't be reused when you want the total for something else, like a report or a test.

**Default parameters and keyword arguments**

You can give a parameter a default value. The caller can then leave it out:

```python
def greet_staff(name, team="Operations"):
    """Return a welcome message for a staff member."""
    return f"Welcome, {name}, to the {team} team!"


print(greet_staff("Priya"))                  # uses the default team
print(greet_staff("Sam", "Finance"))         # overrides it
print(greet_staff(team="IT", name="Jordan"))  # keyword arguments, any order
```

Parameters with defaults must come *after* parameters without defaults.

> **Watch out:** Run `print(add_gst(100))` and you'll see `110.00000000000001`, not `110.0`. Computers store decimals in binary, so tiny rounding errors creep in. For display, format the number (`f"{value:.2f}"`). For comparisons in tests, use `round()`. You'll meet this again in Week 6 testing.

> **Try it:** Write two functions. `gst_component(amount)` returns only the GST part of an ex-GST amount (for $250 that's $25). `format_currency(amount, symbol="$")` returns a string like `$1,234.50`. Then call them together: `print(format_currency(gst_component(250)))`.

> **At work:** Any calculation you do more than once in a spreadsheet, such as a margin, a GST amount or a leave balance, is a candidate for a function. Once it's a function, it's done the same way every time.

The full example is in `code/week4/01_functions_basics.py`.

### Lesson 4.2 Functional decomposition and functions in pseudocode

**Functional decomposition** means breaking a big problem into smaller, named pieces, and then breaking those down again until each piece is simple enough to write. You already do this at work: "Run the end-of-month report" breaks down into "export the data", "clean it", "calculate totals" and "format and send".

For the Expense Tracker, the decomposition looks like this:

```text
Expense Tracker
├── show the menu and get a choice
├── add an expense
│   └── get a valid amount
├── list expenses
│   └── format one expense as a line of text
├── calculate totals by category
├── calculate the grand total including GST
└── search expenses by description
```

Each box becomes a function. The top-level box becomes `main()`, which runs the menu loop and calls the others.

**The main() pattern**

Professional Python scripts usually end like this:

```python
def main():
    """Run the program."""
    ...


if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__":` line means "only run `main()` if this file was run directly". If another file *imports* this one (which is exactly what your unit tests will do in Week 6), the functions become available but the menu doesn't start. It's a small line that makes your code testable.

**Functions in pseudocode**

Pseudocode for a function uses `FUNCTION ... ENDFUNCTION`, with `RETURN` for the value handed back. The main algorithm *calls* the function by name.

```text
FUNCTION totalInclGst(amounts)
    total ← 0
    FOR EACH amount IN amounts
        total ← total + amount
    ENDFOR
    RETURN total × (1 + GST_RATE)
ENDFUNCTION

BEGIN
    GST_RATE ← 0.10
    amounts ← [40, 100, 20]
    grandTotal ← totalInclGst(amounts)
    DISPLAY "Grand total: " + grandTotal
END
```

**Desk checking a function**

When you desk check a function call, give the function its own section of the trace table. Its variables (`total`, `amount`) only exist while it runs.

| Step | Where | amount | total | Output / returned |
|---|---|---|---|---|
| 1 | main | | | amounts = [40, 100, 20] |
| 2 | totalInclGst | | 0 | |
| 3 | totalInclGst | 40 | 40 | |
| 4 | totalInclGst | 100 | 140 | |
| 5 | totalInclGst | 20 | 160 | |
| 6 | totalInclGst | | 160 | returns 176 |
| 7 | main | | | grandTotal = 176, displays "Grand total: 176" |

Check it against the requirement: $160 ex-GST plus 10% is $176. ✔

> **Try it:** Write pseudocode for a function `countOver(amounts, limit)` that returns how many amounts are greater than `limit` (for example, expenses over $100 that need manager approval). Desk check it with `amounts = [40, 150, 100, 220]` and `limit = 100`. What should it return?

### Lesson 4.3 Scope: where a variable lives

**Scope** is the part of a program where a variable can be seen and used.

- A **local** variable is created inside a function. It exists only while that function runs and can't be seen outside it.
- A **global** variable is created at the top level of the file, outside any function. Every function can *read* it.

```python
def show_local():
    """Show that a local variable does not exist outside its function."""
    message = "I only exist inside show_local()"
    print(message)


show_local()
print(message)   # NameError: name 'message' is not defined
```

Each function call gets a fresh, private workspace. Two functions can both have a variable called `total` and they won't interfere with each other. That's a feature, not a limitation.

**Changing a global: the `global` keyword (and why to avoid it)**

If a function *assigns* to a variable, Python treats that variable as local, unless you declare it `global`:

```python
running_total = 0


def add_to_total_bad(amount):
    """Change a global variable (works, but hard to test and trace)."""
    global running_total
    running_total = running_total + amount
```

It works, but it causes trouble as programs grow:

- Any function could change the value, so when it's wrong you have to search the whole program to find out why.
- The function's behaviour depends on hidden outside state, which makes it hard to test.
- You can't easily reuse the function for a second total.

**The better way: pass data in, return data out**

```python
def add_to_total_good(total, amount):
    """Return a new total; data comes in and goes out explicitly."""
    new_total = total + amount
    return new_total


total = 0
total = add_to_total_good(total, 50)
total = add_to_total_good(total, 25)
print(total)   # 75
```

Everything the function needs comes in through its parameters, and everything it produces goes out through `return`. You can understand it just by reading it.

**So what's a "correctly scoped variable"?**

For this course and the AT1 assessment, aim for this:

| Kind of variable | Where it belongs | Example |
|---|---|---|
| Constants that never change | Global, UPPER_CASE names | `GST_RATE = 0.10`, `MENU_LINE = "-" * 40` |
| The program's main data | Created in `main()`, passed to functions as arguments | `expenses = []` |
| Working variables inside a calculation | Local to that function | `total`, `term`, `matches` |
| Loop counters | Local to the function that loops | `for expense in expenses:` |

> **Watch out:** Lists and dictionaries are *mutable*, meaning they can be changed in place. If you pass a list into a function and the function calls `.append()`, the caller's list changes too, because both names point to the same list. That's how `add_expense(expenses, categories)` in the project can add to the list without `global` and without returning it. Reassigning a parameter (`price = price - discount`) does *not* change the caller's variable.

> **Try it:** Predict the output before running it:

```python
def apply_discount(price):
    """Return the price with a 10% discount."""
    discount = price * 0.1
    price = price - discount
    return price


price = 200
new_price = apply_discount(price)
print(price, new_price)
```

The scope examples are in `code/week4/02_scope.py`.

### Lesson 4.4 Data structures: lists, tuples, dictionaries and sets

A **data structure** is a way of organising several values under one name so you can store, find and process them efficiently. Choosing the right one is like choosing between a spreadsheet column, a form, a filing index and a tick-list. Each suits a different job.

**List: an ordered collection that can change**

```python
amounts = [42.50, 18.00, 120.00]
amounts.append(9.95)            # add to the end
print(amounts[0], amounts[-1])  # first and last items (indexes start at 0)
print(len(amounts), sum(amounts), max(amounts))
```

Use a list when **order matters** and items get **added or removed**, such as a queue of help-desk tickets or expenses in the order they were entered. Lists allow duplicates.

Common operations: `append()`, `insert()`, `remove()`, `pop()`, `sort()`, `sorted()`, `len()`, indexing `[i]`, slicing `[a:b]`, `in`.

**Tuple: an ordered collection that can't change**

```python
office_location = ("Melbourne", "VIC", 3000)
city, state, postcode = office_location   # "unpacking"
```

Use a tuple for a **fixed group of related values** that shouldn't be altered, such as a coordinate, a date split into parts, or a function returning two values at once. Because tuples can't be changed (they're *immutable*), they protect data from accidental edits.

**Dictionary: look up a value by its key**

```python
expense = {"date": "2026-11-30", "description": "Taxi",
           "category": "Travel", "amount": 42.50}
print(expense["amount"])                 # look up by key
expense["amount"] = 45.00                # change a value
print(expense.get("approver", "not set"))  # safe lookup with a default
```

Use a dictionary when each value has a **meaningful label**, like fields on a form, or when you need **fast lookup by name**, such as staff ID to name, or category to running total. Keys must be unique.

**Set: unique items, no order**

```python
categories = {"Travel", "Catering", "Travel", "Stationery"}
print(categories)            # the duplicate "Travel" is dropped
print("Travel" in categories)
categories.add("Catering")   # already there, so nothing changes
```

Use a set when you only care about **whether something is present** and want **duplicates removed automatically**, such as unique attendees, unique categories, or the people who've completed a training module.

**Choosing the right one**

| | List | Tuple | Dictionary | Set |
|---|---|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` | `{"a": 1}` | `{1, 2, 3}` |
| Ordered? | Yes | Yes | Yes (keeps insertion order) | No |
| Can change? | Yes | No | Yes | Yes |
| Duplicates? | Allowed | Allowed | Keys unique | Not allowed |
| Access by | Position `[0]` | Position `[0]` | Key `["amount"]` | Membership `in` |
| Workplace example | Tickets in a queue | Office address | An employee record | Unique sign-ins |

> **Tip:** An empty set is `set()`, not `{}`. `{}` creates an empty *dictionary*.

> **Assessment link:** Q13 asks you to list and describe two basic data structures. Copy the table above into your logbook in your own words, with one example of your own for each row.

> **Try it:** Create a list of three meeting rooms. Each room is a dictionary with `name`, `capacity` and `has_screen`. Loop through the list and print the rooms that seat at least 6 people *and* have a screen.

### Lesson 4.5 Combining structures: a list of dictionaries

Real data is usually a **table of records**: many rows, each with the same named fields. In Python, the natural fit is a **list of dictionaries**. Each dictionary is one row, and the list holds the rows in order.

```python
expenses = [
    {"date": "2026-11-28", "description": "Taxi", "category": "Travel", "amount": 42.50},
    {"date": "2026-11-29", "description": "Team lunch", "category": "Catering", "amount": 120.00},
    {"date": "2026-11-30", "description": "Train", "category": "Travel", "amount": 8.20},
]

for item in expenses:
    print(item["description"], item["amount"])
```

If you've used Excel, this will feel familiar. The list is the sheet, each dictionary is a row, and the keys are the column headings. It's also exactly the shape pandas works with in Week 5.

**A dictionary as an accumulator**

To total by category, use a dictionary where each key is a category and each value is a running total:

```python
totals = {}
for item in expenses:
    category = item["category"]
    totals[category] = totals.get(category, 0) + item["amount"]
print(totals)   # {'Travel': 50.7, 'Catering': 120.0}
```

`totals.get(category, 0)` means "the current total for this category, or 0 if we haven't seen it yet". This is the Python equivalent of a pivot table or `SUMIF`.

**Data structures in pseudocode**

Pseudocode doesn't need Python syntax, but it should be clear what structure you're using:

```text
FUNCTION categoryTotals(expenses)
    totals ← empty dictionary
    FOR EACH expense IN expenses
        category ← expense.category
        IF category IN totals THEN
            totals[category] ← totals[category] + expense.amount
        ELSE
            totals[category] ← expense.amount
        ENDIF
    ENDFOR
    RETURN totals
ENDFUNCTION
```

Desk check it with the three expenses above:

| Step | expense | category | totals (after step) |
|---|---|---|---|
| 1 | | | {} |
| 2 | Taxi 42.50 | Travel | {Travel: 42.50} |
| 3 | Team lunch 120.00 | Catering | {Travel: 42.50, Catering: 120.00} |
| 4 | Train 8.20 | Travel | {Travel: 50.70, Catering: 120.00} |

Returned: {Travel: 50.70, Catering: 120.00}. ✔

> **Try it:** Five people signed in to a meeting: `["Priya", "Sam", "priya ", "Jordan", "Sam"]`. Write pseudocode, then Python, to count the *unique* attendees. Hint: use a set, and think about the messy `"priya "` entry. You'll need Lesson 4.6 for that.

All the data structure examples are in `code/week4/03_data_structures.py`.

### Lesson 4.6 String manipulation for clean data and clear output

Most data that enters a program arrives as **text**: typed by users, exported from systems, copied from emails. That text is often messy: extra spaces, inconsistent capitals, values joined together. String manipulation is how you clean it up on the way in and present it clearly on the way out.

> **At work:** "Travel", "travel " and "TRAVEL" look the same to a person, but to a computer they're three different categories. Your monthly report then shows three Travel lines with three wrong subtotals. Most data-quality problems in spreadsheets and reports start as string problems.

**Cleaning text**

```python
raw_name = "   jordan LEE  "
clean_name = raw_name.strip().title()   # "Jordan Lee"
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `strip()` | Removes spaces (and newlines) from both ends | `"  Taxi ".strip()` | `"Taxi"` |
| `lower()` / `upper()` | All lower / upper case | `"Travel".lower()` | `"travel"` |
| `title()` | Capitalises each word | `"team lunch".title()` | `"Team Lunch"` |
| `replace(old, new)` | Swaps text | `"N/A".replace("/", "")` | `"NA"` |

You can **chain** methods: `text.strip().lower()`. Each one returns a new string. Strings are immutable, so the original never changes. Assign the result if you want to keep it.

**Joining strings: concatenation and f-strings**

```python
first = "Jordan"
last = "Lee"
print("Concatenation: " + first + " " + last)
print(f"Name: {first} {last}")
```

Concatenation with `+` only works between strings. `"Total: " + 42.5` causes a `TypeError`, so you'd need `str(42.5)`. **f-strings** are usually clearer and handle conversion for you.

**Formatting numbers and columns with f-strings**

| Format | Meaning | Example | Result |
|---|---|---|---|
| `{x:.2f}` | 2 decimal places | `f"{42.5:.2f}"` | `42.50` |
| `{x:,.2f}` | Thousands separator, 2 dp (currency) | `f"${1234.5:,.2f}"` | `$1,234.50` |
| `{s:<12}` | Left-align in 12 characters | `f"{'Travel':<12}|"` | `Travel      |` |
| `{x:>10,.2f}` | Right-align a number in 10 characters | `f"{1234.5:>10,.2f}"` | `  1,234.50` |
| `{s:<12.12}` | Left-align and cut off at 12 characters | handy for long descriptions | |

Right-aligning money in a column makes the decimal points line up. It's a small touch that makes output look professional.

**Length, slicing and searching**

```python
invoice = "INV-2026-00417"
print(len(invoice))              # 14
print(invoice[:3])               # "INV"   - first three characters
print(invoice[4:8])              # "2026"  - characters 4 up to (not including) 8
print(invoice[-5:])              # "00417" - last five characters
print(invoice.startswith("INV")) # True
print(invoice.find("2026"))      # 4  (position where it starts)
print(invoice.find("XYZ"))       # -1 (not found)
print("2026" in invoice)         # True
```

Slicing uses `[start:stop]`. The start is included and the stop is not. Leaving out start means "from the beginning". Leaving out stop means "to the end". Negative numbers count from the end.

**Splitting and joining**

```python
line = "2026-11-30|Taxi to client|Travel|42.50"
parts = line.split("|")        # ['2026-11-30', 'Taxi to client', 'Travel', '42.50']
print(", ".join(parts))        # 2026-11-30, Taxi to client, Travel, 42.50
```

`split()` turns one string into a list, and `join()` turns a list back into one string. This is exactly how you'll save and load expenses from a text file next week. Notice the result of `split()` is still text: `"42.50"` needs `float()` before you can add it up.

**Case-insensitive searching**

```python
description = "Taxi to CLIENT site"
search_term = " client"
print(search_term.strip().lower() in description.lower())   # True
```

Clean *both* sides (strip and lower-case) before comparing. That one line makes your search forgiving of how users type.

> **Try it:** Write a function `split_email(raw_email)` that takes something messy like `"  Jordan.LEE@Example.COM "` and returns a tuple `("jordan.lee", "example.com")`. Use `strip()`, `lower()`, `find("@")` and slicing. If there's no `@`, return `("", "")`. Bonus: turn the username into a display name, `"Jordan Lee"`, using `replace()` and `title()`.

All the string examples are in `code/week4/04_strings.py`. Sample solutions to every Try it are in `code/week4/tryit_solutions.py`, but attempt them first.

## Project build: Team Expense Tracker – step 4

**Goal:** Refactor your Week 3 tracker into functions and store full expense records. At the end of this step the tracker meets requirements 1–5 and 8 from the course overview. Saving to a file (requirements 6–7) comes in Week 5.

**Where you're starting from (Week 3):** a `while` loop menu, a `try`/`except` validated amount, and a list that holds only the amounts.

### Step-by-step

1. **Commit first.** Before changing anything, commit your Week 3 version to Git with a message like `Week 3 complete - before refactor`. If the refactor goes wrong, you can always get back.
2. **Write the decomposition.** In your `docs` folder (or README), list the functions you'll create and a one-line purpose for each. Use the decomposition tree from Lesson 4.2.
3. **Pseudocode one new function.** Write pseudocode for `category_totals` or `search_expenses` and desk check it with three sample expenses. Keep this in your repo. It's the same evidence AT1 asks for.
4. **Create the functions** listed below. Give each one a one-line docstring.
5. **Move the main data into `main()`.** `expenses = []` (a list of dictionaries) and `categories = set()` should be created inside `main()` and passed to the functions that need them. The only globals should be constants: `GST_RATE` and `LINE`.
6. **Store each expense as a dictionary** with the keys `date`, `description`, `category` and `amount`. Get the date with `datetime.date.today().isoformat()` (you imported `datetime` in Week 2).
7. **Clean the input.** Use `strip()` on descriptions and `strip().title()` on categories, so "travel " and "Travel" are counted together. Reject an empty description or category.
8. **Format the output.** Use f-strings so amounts line up in a column, with `$` and two decimal places.
9. **Test as you go.** After each function, run the program and try the new option, including odd input such as blank text, lower-case categories and a search with no matches.
10. **Commit** with a message like `Week 4 - refactor into functions, list of dicts, search`.

| Function | Parameters | Returns | Purpose |
|---|---|---|---|
| `show_menu()` | none | the user's choice (string) | Display the menu and read a choice |
| `get_amount()` | none | a positive float | Your Week 3 validation loop, moved into a function |
| `add_expense(expenses, categories)` | the list and the set | nothing (changes the list and set) | Read, clean and store one expense |
| `format_expense(number, expense)` | a line number and one expense | a formatted string | One line of output |
| `list_expenses(expenses)` | the list | nothing (prints) | Show expenses in the order entered |
| `category_totals(expenses)` | the list | a dictionary of category → total | Calculate totals (no printing) |
| `show_category_totals(expenses, categories)` | the list and the set | nothing (prints) | Display the totals neatly |
| `total_incl_gst(expenses)` | the list | a float | Grand total × (1 + GST_RATE) |
| `search_expenses(expenses, search_term)` | the list and a string | a list of matching expenses | Case-insensitive description search |
| `main()` | none | nothing | Create the data, run the menu loop |

Notice the pattern: **calculation functions return values** (`category_totals`, `total_incl_gst`, `search_expenses`), while **display functions print**. In Week 6 you'll write unit tests for the calculation functions, and this separation is what makes that possible.

### Target code (end of Week 4)

Try to write it yourself first, using the table above. Then compare with this version. It's also in `code/week4/expense_tracker.py`. Yours doesn't have to match line for line. What matters is that it meets the requirements and follows the style guide.

```python
"""Team Expense Tracker - end of Week 4 (functions and data structures).

Expenses are kept in memory as a list of dictionaries.
Saving to a file is added in Week 5.
"""

import datetime

GST_RATE = 0.10
LINE = "-" * 40


def show_menu():
    """Display the main menu and return the user's choice."""
    print(LINE)
    print("Team Expense Tracker")
    print("1. Add an expense")
    print("2. List expenses")
    print("3. Totals by category")
    print("4. Grand total including GST")
    print("5. Search expenses")
    print("6. Exit")
    return input("Select option: ").strip()


def get_amount():
    """Ask for an amount until a valid positive number is entered."""
    while True:
        try:
            amount = float(input("Amount (ex GST): $"))
            if amount > 0:
                return amount
            print("Amount must be greater than zero.")
        except ValueError:
            print("Please enter a number, e.g. 42.50")


def add_expense(expenses, categories):
    """Ask for expense details and add a new expense dictionary to the list."""
    description = input("Description: ").strip()
    category = input("Category: ").strip().title()
    if description == "" or category == "":
        print("Description and category are required. Expense not added.")
        return
    amount = get_amount()
    expense = {
        "date": datetime.date.today().isoformat(),
        "description": description,
        "category": category,
        "amount": amount,
    }
    expenses.append(expense)
    categories.add(category)
    print(f"Added: {description} ({category}) ${amount:,.2f}")


def format_expense(number, expense):
    """Return one expense as a neatly formatted line of text."""
    return (f"{number:>3}. {expense['date']}  {expense['description']:<22.22}"
            f" {expense['category']:<12.12} ${expense['amount']:>9,.2f}")


def list_expenses(expenses):
    """Print every expense in the order it was entered."""
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(format_expense(number, expense))


def category_totals(expenses):
    """Return a dictionary of category name -> total amount ex GST."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


def show_category_totals(expenses, categories):
    """Print the total spend for each category, in alphabetical order."""
    totals = category_totals(expenses)
    if len(totals) == 0:
        print("No expenses recorded yet.")
        return
    print(f"{len(categories)} categories used")
    for category in sorted(totals):
        print(f"{category:<15} ${totals[category]:>10,.2f}")


def total_incl_gst(expenses):
    """Return the grand total of all expenses including GST."""
    total_ex_gst = 0
    for expense in expenses:
        total_ex_gst = total_ex_gst + expense["amount"]
    return total_ex_gst * (1 + GST_RATE)


def search_expenses(expenses, search_term):
    """Return a list of expenses whose description contains the search term."""
    term = search_term.strip().lower()
    matches = []
    for expense in expenses:
        if term in expense["description"].lower():
            matches.append(expense)
    return matches


def main():
    """Run the menu loop until the user chooses to exit."""
    expenses = []
    categories = set()
    running = True
    while running:
        choice = show_menu()
        print(LINE)
        if choice == "1":
            add_expense(expenses, categories)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses, categories)
        elif choice == "4":
            print(f"Grand total incl. GST: ${total_incl_gst(expenses):,.2f}")
        elif choice == "5":
            term = input("Search for: ")
            matches = search_expenses(expenses, term)
            print(f"{len(matches)} match(es) for '{term.strip()}'")
            if len(matches) > 0:
                list_expenses(matches)
        elif choice == "6":
            running = False
            print("Goodbye!")
        else:
            print("Invalid option, please choose 1-6.")


if __name__ == "__main__":
    main()
```

### Sample run

```text
Select option: 1
----------------------------------------
Description:   Taxi to client
Category:  travel
Amount (ex GST): $42.5
Added: Taxi to client (Travel) $42.50
...
Select option: 2
----------------------------------------
  1. 2026-11-30  Taxi to client         Travel       $    42.50
  2. 2026-11-30  Team lunch             Catering     $   120.00
  3. 2026-11-30  taxi home              Travel       $    20.00
...
Select option: 3
----------------------------------------
2 categories used
Catering        $    120.00
Travel          $     62.50
...
Select option: 4
----------------------------------------
Grand total incl. GST: $200.75
...
Select option: 5
----------------------------------------
Search for:  TAXI
2 match(es) for 'TAXI'
  1. 2026-11-30  Taxi to client         Travel       $    42.50
  2. 2026-11-30  taxi home              Travel       $    20.00
```

Check the GST maths yourself: 42.50 + 120.00 + 20.00 = 182.50, and 182.50 × 1.1 = 200.75. ✔

### Self-check before you move on

- Every function has a one-line docstring directly under `def`.
- There's no `global` keyword anywhere, and the only top-level variables are UPPER_CASE constants.
- You're using at least two data structures: a list (of dictionaries), a dictionary (totals) and a set (categories).
- You're using at least three string operations: `strip()`, `title()`/`lower()`, `in`, and f-string formatting.
- The program still runs end-to-end, and you've committed and pushed to GitHub.

> **Assessment link:** This checklist maps almost one-to-one onto AT1 criteria C11, C14 and C16. When you get to the assessment, you'll do the same things in a different scenario.

## Practice with generative AI

Attempt each problem on your own first. Only ask for a solution or feedback **after** you've written your own pseudocode or code. The skill is in the attempt, and AT1 is done under supervision without AI help.

1. *Functions in pseudocode:* "Give me a problem I can use to practise algorithmic problem solving in pseudocode. The problem must support functional decomposition, i.e. have code that can be separated out into functions and the functions called within the algorithm. Use a workplace scenario. Don't give me the solution yet; I'll ask for feedback after I've attempted my own."
2. *Data structures:* "Give me a problem I can use to practise pseudocode that needs lists, sets and/or tuples and a dictionary. Don't give me the solution immediately."
3. *Strings:* "Give me a problem that needs string manipulation for both cleaning data and presenting it neatly, such as tidying a list of staff names and emails exported from a system. Don't give me the solution yet."
4. *Feedback:* "Give me feedback on my solution. Check that every variable is correctly scoped, that functions return values rather than relying on globals, and that I've chosen sensible data structures: <paste your pseudocode or Python here>"

> **Tip:** When the AI gives feedback, ask it *why*. "Why is a set better than a list here?" is worth more than the fix itself.

## Knowledge check

1. What is the difference between a parameter and an argument?
2. A function has no `return` statement. What value does calling it give back?
   - A. `0`
   - B. An empty string
   - C. `None`
   - D. An error
3. Why does the course's style guide prefer functions that return values over functions that change global variables? Give two reasons.
4. What does `if __name__ == "__main__":` do, and why is it useful?
5. Which data structure is the best fit for each? (a) A list of unique postcodes that customers came from. (b) A staff ID mapped to the staff member's name. (c) Help-desk tickets in the order they arrived. (d) The fixed latitude and longitude of the head office.
6. Given `code = "SYD-0042-B"`, what do `code[:3]`, `code[4:8]` and `code[-1]` return?
7. What does `"  Team LUNCH ".strip().title()` return?
8. Which line prints `$1,234.50`?
   - A. `print(f"${1234.5:.2f}")`
   - B. `print(f"${1234.5:,.2f}")`
   - C. `print("$" + 1234.5)`
   - D. `print(f"${1234.5:,}")`

## Logbook and reflection

Spend 10 minutes on these. Keep your logbook somewhere you can find it during AT2.

1. **Q13 notes:** In your own words, describe the list, tuple, dictionary and set, with a workplace example for each. Which two did you use in your project, and why?
2. **Scope:** Explain, as you would to a colleague, the difference between a local and a global variable. Why did you keep `expenses` inside `main()`?
3. **Strings and data quality:** Describe a time at work when inconsistent text (spelling, capitals, extra spaces) caused a problem in a report or system. Which string method would have prevented it?
4. **Refactoring:** What was easier, and what was harder, after splitting your tracker into functions?

Post your answer to question 3 in the discussion forum and reply to one classmate's post.

## Resources

- [W3Schools – Python functions](https://www.w3schools.com/python/python_functions.asp)
- [W3Schools – Python scope](https://www.w3schools.com/python/python_scope.asp)
- [Python docs – Data structures tutorial](https://docs.python.org/3/tutorial/datastructures.html)
- [W3Schools – Python string methods reference](https://www.w3schools.com/python/python_ref_string.asp)
- [Video – Python functions](https://youtu.be/89cGQjB5R4M?si=hKQJNqriKNB9HIJA)
- [Video – Python variable scope](https://youtu.be/38uGbVYICwg?si=5hJqkldguzY_W59v)
- [Video – Lists, tuples, sets and dictionaries](https://youtu.be/gOMW_n2-2Mw?si=ihsaE1Ouk7DIEpBI)
- [Video – Python string manipulation](https://youtu.be/k_5Q_dHSMCw?si=uSi0njCi6y0vrGmt)
- [PEP 8 – Function and variable names](https://peps.python.org/pep-0008/#function-and-variable-names)
- Week 4 code: `code/week4/` (lesson examples, `expense_tracker.py`, `tryit_solutions.py`, `test_week4_functions.py`)

## Facilitator notes

### Knowledge check answers

1. A parameter is the variable name in the function definition (`def add_gst(amount)`). An argument is the actual value passed when calling it (`add_gst(100)`).
2. C, `None`.
3. Any two of: easier to test (inputs and outputs are explicit); easier to debug (the value can't be changed from elsewhere); the function can be reused with different data; the code is easier to read and understand on its own.
4. It runs `main()` only when the file is executed directly, not when it's imported. This lets other scripts and unit tests import the functions without starting the menu.
5. (a) set, (b) dictionary, (c) list, (d) tuple.
6. `"SYD"`, `"0042"`, `"B"`.
7. `"Team Lunch"`.
8. B.

### Try it answers

- **4.1:** `gst_component(250)` returns `25.0`. `format_currency(1234.5)` returns `"$1,234.50"`. See `tryit_solutions.py`.
- **4.2:** `countOver([40, 150, 100, 220], 100)` returns **2**. 100 is *not* greater than 100, which is a useful discussion point about `>` vs `>=` and about checking business rules ("over $100" vs "$100 or more") with the client.
- **4.3:** prints `200 180.0`. Reassigning the parameter `price` inside the function creates a local change only, so the global `price` is untouched.
- **4.4:** Banksia and Grevillea.
- **4.5:** 5 sign-ins, 3 unique people (Jordan, Priya, Sam), once each name is cleaned with `strip().title()` before being added to the set. Without cleaning, you get 4, which is a good illustration of the data-quality point.
- **4.6:** returns `("jordan.lee", "example.com")`. With no `@`, returns `("", "")`.

### Common misconceptions

- **Printing instead of returning.** Students write `print(total)` inside a calculation function and then can't use the value. Reinforce "calculate and return; display separately".
- **Calling vs referencing.** `total_incl_gst` without brackets is the function itself, not its result. Watch for `print(total_incl_gst)` showing `<function ...>`.
- **Overusing `global`.** Students coming from spreadsheets think of all data as "visible everywhere". Show the passing-in pattern and point out that AT1 criterion C11 is about *correct* scoping.
- **`{}` for an empty set.** It's a dictionary. Use `set()`.
- **Forgetting that `split()` returns strings.** `"42.50"` must be converted with `float()` before arithmetic. This comes up again in Week 5 file loading.
- **Expecting string methods to change the original.** `name.strip()` on its own line does nothing useful. It needs `name = name.strip()`.
- **Off-by-one slicing.** The stop index is excluded. Have students say `[4:8]` aloud as "from 4 up to, not including, 8".

### Timing tips

- This is a content-heavy week. If time is short, prioritise Lessons 4.1, 4.3 and 4.4 in the live session (they underpin C11 and C14), and leave the string details to self-paced study. Students find strings intuitive.
- The breakout "Which data structure?" activity works well with these scenarios: unique visitors to a website; a product SKU mapped to a price; a print queue; RGB colour values; staff who've completed compliance training; monthly sales figures in order.
- Some students will be tempted to copy the target code directly. Encourage them to diff their own version against it instead. The point is the refactoring practice, not the final file.
- Remind students AT2 is now released. Recommend they draft Q07–Q13 this week while the material is fresh.
- `test_week4_functions.py` gives a quick preview of Week 6. Run it during the workshop to show that returned values can be checked automatically. (Run it from inside the `week4` folder so the import works.)
