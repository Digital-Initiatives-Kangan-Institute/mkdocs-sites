# Week 2: Python Fundamentals and Decisions

Last week you planned like a programmer: you read a brief, wrote pseudocode and desk-checked it. This week you write real Python. You'll learn the basic building blocks every program uses (variables, data types, operators and expressions), how to make your program take different paths with `if` statements, how to borrow ready-made code from Python's libraries, and how to write code a colleague can read. By the end of the week your Team Expense Tracker will take an expense, work out the GST and print a tidy summary.

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Skim the W3Schools syntax and variables pages; watch the weighted decision matrix video |
| 2. Live workshop | 60 min | Live online (recorded) | Syntax rules and PEP 8 demo, operators and expressions, building an if/elif menu together |
| 3. Learn & practise | 100 min | Self-paced | Lessons 2.1–2.8 with "Try it" exercises |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 2: first working script plus a decision matrix record |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, logbook entry, forum post |

## Learning outcomes

By the end of this week you will be able to:

- Explain and apply Python's basic syntax rules: indentation, one statement per line, case sensitivity and colon-led blocks.
- Apply the PEP 8 style guide areas your organisation focuses on: indentation, blank lines, whitespace and naming.
- Declare variables and use the core data types `int`, `float`, `str`, `bool` and `None`, converting between them when needed.
- Use arithmetic, comparison, logical and assignment operators to build expressions.
- Get input from a user and display formatted output with f-strings.
- Write decisions using `if`, `if-else` and `if-elif-else`, including conditions joined with `and`, `or` and `not`.
- Import and use functions from Python's standard library.
- Write clear single-line and block comments.
- Use a formal weighted decision matrix to choose between syntax options and record the decision.

## Assessment links

| Code | What it means | Where you practise it this week |
|---|---|---|
| C05 | Write a script from your pseudocode using basic language elements | Lesson 2.5, Project build |
| C07 | Apply syntax rules and programming standards (show 2 standards with 2 examples each) | Lessons 2.1–2.2, Project build |
| C08 | Use a formal decision-making matrix to choose syntax | Lesson 2.8, Project build |
| C09 | Use comments consistently to document your script | Lesson 2.7, Project build |
| C10 | Use data types, operators and expressions | Lessons 2.3–2.4 |
| C12 | Use at least one library function | Lesson 2.6 (`datetime`, `math`) |
| C13 | Use selection with logical operators (sequence and iteration follow in Week 3) | Lesson 2.5 |
| Q07–Q10 | Data types, operators, variables and expressions | Lessons 2.3–2.4 |
| Q11, Q16 | Syntax rules and organisational coding standards | Lessons 2.1–2.2 |
| Q17, Q18 | How to use comments; single-line and block comment examples | Lesson 2.7 |

## Prepare (before the live workshop)

Spend about 20 minutes on the following. Don't try to memorise anything; you just want the ideas to look familiar when we meet.

1. Skim [Python Syntax (W3Schools)](https://www.w3schools.com/python/python_syntax.asp). Notice how indentation is used.
2. Skim [Python Variables](https://www.w3schools.com/python/python_variables.asp) and [Python Data Types](https://www.w3schools.com/python/python_datatypes.asp).
3. Watch the short video on weighted decision matrices: [Weighted decision matrix (YouTube)](https://youtu.be/WpLXbV0jm9c?si=UoDXrky3E_uYKzln).
4. Open VS Code and confirm you can run last week's `hello.py` file. If it won't run, post in the forum before the workshop so we can fix it together.

> **Tip:** Have your Week 1 pseudocode for "add expense" open during the workshop. Today we turn it into code.

## Live workshop plan (60 minutes)

| Time | Activity | Who |
|---|---|---|
| 0:00–0:05 | Welcome, check-in, quick poll: "What's one repetitive task at work you'd love to automate?" | All |
| 0:05–0:15 | Demo: Python syntax rules and the PEP 8 areas from the Organisational Coding Style Guide (indentation, blank lines, whitespace, naming) | Teacher |
| 0:15–0:27 | Live coding: variables, data types and type conversion, then a GST calculation using operators and an f-string | Teacher, students follow along |
| 0:27–0:42 | Guided build: an if/elif/else menu choice, using `and`/`or`; importing `datetime` for today's date. Students code in pairs in breakout rooms | Students |
| 0:42–0:52 | Weighted decision matrix: as a class, score 4 spaces vs tab vs 2 spaces for indentation | All |
| 0:52–0:60 | Walk through this week's project build, Q&A, preview of Week 3 | Teacher |

## Lessons

### Lesson 2.1: Python syntax rules

**Syntax** is the set of rules for how code must be written so Python can understand it, like grammar for a spoken language. Break a grammar rule in an email and people still understand you. Break a syntax rule in Python and the program won't run. Here are the rules you'll meet every day.

**Rule 1: One statement per line.** In many languages each statement ends with a semicolon (`;`). In Python, the **end of the line** ends the statement.

```python
print("Expense saved")
print("Returning to menu")
```

**Rule 2: Blocks start with a colon and are shown by indentation.** Other languages use curly braces `{ }` to group lines of code. Python uses indentation instead. A line ending in a colon (`:`) starts a block, and every line in that block is indented by the same amount.

```python
amount = 1200
if amount > 1000:
    print("Needs manager approval")    # inside the if block
    print("Email sent to manager")     # still inside the block
print("Done")                          # back outside the block
```

If the indentation is inconsistent, Python stops with an `IndentationError`. Indentation is not decoration in Python: it changes what the code means.

**Rule 3: Python is case-sensitive.** `amount`, `Amount` and `AMOUNT` are three different names. `Print("hi")` fails because the function is called `print`.

**Rule 4: Text goes in quotes.** Strings (text) are wrapped in matching single or double quotes: `"Travel"` or `'Travel'`. Numbers are not quoted: `48.50`.

**Rule 5: `#` starts a comment.** Python ignores everything after `#` on a line. More on comments in Lesson 2.7.

> **Try it:** Type the `if amount > 1000` example above into VS Code and run it. Then remove the indentation from the first `print` line and run it again. Read the error message. What line does it point to?

### Lesson 2.2: Coding standards: PEP 8 and our organisation's style guide

Code that runs isn't automatically good code. In a workplace, other people need to read, fix and extend what you write, sometimes years later. That's why organisations adopt **coding standards**. For Python, the industry standard is **PEP 8** ([PEP 8 Style Guide](https://peps.python.org/pep-0008/)). Our Organisational Coding Style Guide asks junior programmers to focus on four parts of it, plus one house rule.

**1. Indentation:** use 4 spaces per indentation level.

```python
if category == "Travel":
    print("Check the travel policy")
```

**2. Blank lines:** use two blank lines around top-level functions (and classes), and one blank line inside functions to separate logical sections. Don't scatter blank lines randomly.

**3. Whitespace in expressions and statements:** one space either side of assignment and comparison operators, no space just inside brackets, and no space before a comma.

```python
# Good
total = amount + gst
print(total, category)

# Avoid
total=amount+gst
print( total , category )
```

**4. Naming conventions:** names should be descriptive and follow the agreed style.

| What | Style | Example |
|---|---|---|
| Variables and functions | lowercase_with_underscores (snake_case) | `total_inc_gst`, `show_menu()` |
| Constants (values that never change) | UPPER_CASE_WITH_UNDERSCORES | `GST_RATE`, `MAX_AMOUNT` |
| Classes (later in your learning) | CapitalisedWords | `ExpenseReport` |

Avoid single letters like `x` or `a` except for very short-lived counters. `amount_ex_gst` tells a reader far more than `a`.

**5. House rule (different to PEP 8):** every function, except the main program, has a short one-line comment directly underneath the function declaration explaining its purpose. You'll write functions properly in Week 4, but here's the pattern so you recognise it:

```python
def calculate_gst(amount):
    # Returns the GST payable on an amount excluding GST
    return amount * GST_RATE
```

> **Assessment link:** In the practical assessment (C07) you must show at least **two** standards from the style guide and **two places** in your script where you applied each one. Start a habit now: as you code, note line numbers where you applied a standard.

> **Tip:** In VS Code, install the free **Pylint** or **Flake8** extension. It underlines PEP 8 problems as you type, like a spell-checker for style.

### Lesson 2.3: Variables and data types

A **variable** is a named place to store a value so your program can use it later. Think of it as a labelled cell in a spreadsheet: the label is the variable name, the contents is its value. You create a variable by **assigning** a value with `=`:

```python
staff_name = "Priya Shah"
hours_worked = 38
```

You can read `=` as "is set to". It's not "equals" in the maths sense: `hours_worked = hours_worked + 2` is perfectly valid and means "set hours_worked to its current value plus 2".

Every value has a **data type**, which tells Python what kind of value it is and what you can do with it. Python works out the type automatically from the value (this is called dynamic typing).

| Data type | What it stores | Example |
|---|---|---|
| `int` | Whole numbers, positive or negative | `38`, `-5`, `2026` |
| `float` | Numbers with a decimal point | `42.50`, `0.10` |
| `str` | Text (a "string" of characters) | `"Catering"`, `'2026-11-30'` |
| `bool` | Exactly one of two values: `True` or `False` | `is_full_time = True` |
| `NoneType` | The special value `None`, meaning "no value (yet)" | `manager_notes = None` |

You can check a value's type with `type()`. Run `code/week2/variables_and_types.py`:

```python
staff_name = "Priya Shah"       # str
hours_worked = 38               # int
hourly_rate = 42.50             # float
is_full_time = True             # bool
manager_notes = None            # NoneType - "no value yet"

print(type(staff_name))         # <class 'str'>
print(type(hourly_rate))        # <class 'float'>
```

**Type conversion (casting).** Sometimes a value arrives as the wrong type. Anything a user types into `input()`, and anything you read from a text file, is **always a string**. Before you can do maths with it you must convert it:

```python
amount_text = "125.80"          # text
amount = float(amount_text)     # now a number
print(amount + 10)              # 135.8

print(int("42") + 1)            # 43
print(str(38) + " hours")       # 38 hours
print(int(9.99))                # 9 - int() cuts off the decimals, it doesn't round
print(round(9.99))              # 10
```

> **Watch out:** `"10" + "5"` gives `"105"`, not `15`. Adding two strings joins them together. If your totals look strange, check whether you forgot to convert input to a number.

> **At work:** When you export a report to CSV and open it in a text editor, every value is text. Converting types is exactly what Excel does silently when it decides a column is "Number". In Python you do it yourself, which means you are in control.

### Lesson 2.4: Operators and expressions

An **operator** is a symbol that performs an operation on one or more values. An **expression** is any combination of values, variables and operators that Python can work out (evaluate) to produce a single value. `amount * GST_RATE` is an expression; its result might be `4.8`.

**Arithmetic operators** do maths:

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Add | `7 + 3` | `10` |
| `-` | Subtract | `7 - 3` | `4` |
| `*` | Multiply | `7 * 3` | `21` |
| `/` | Divide (always gives a float) | `7 / 3` | `2.333...` |
| `//` | Whole-number (floor) division | `7 // 3` | `2` |
| `%` | Remainder (modulus) | `7 % 3` | `1` |
| `**` | Power | `7 ** 2` | `49` |

**Comparison operators** compare two values and always produce a `bool` (`True` or `False`): `==` equal to, `!=` not equal to, `>`, `<`, `>=`, `<=`.

> **Watch out:** `=` assigns a value; `==` compares two values. `if amount = 100:` is a syntax error. You meant `if amount == 100:`.

**Logical operators** combine `True`/`False` values:

| Operator | True when... | Example |
|---|---|---|
| `and` | both sides are True | `amount > 0 and has_receipt` |
| `or` | at least one side is True | `category == "Travel" or category == "Taxi"` |
| `not` | flips True to False and vice versa | `not has_receipt` |

**Assignment operators** store values. Besides `=`, there are shortcuts like `+=`, `-=` and `*=`:

```python
running_total = 0
running_total += 48.00      # same as running_total = running_total + 48.00
running_total += 12.50
print(running_total)        # 60.5
```

**Precedence:** just like school maths, `*` and `/` happen before `+` and `-`. Use brackets to make your intention obvious: `(100 + 50) * 2` is 300, while `100 + 50 * 2` is 200.

Here's a worked GST example (from `code/week2/operators_and_expressions.py`):

```python
GST_RATE = 0.10

taxi_fare = 48.00
gst = taxi_fare * GST_RATE
total_inc_gst = taxi_fare + gst
print(f"Fare ${taxi_fare:.2f} + GST ${gst:.2f} = ${total_inc_gst:.2f}")
# Fare $48.00 + GST $4.80 = $52.80
```

**Input and output with f-strings.** `input("prompt")` shows a prompt, waits for the user to type and press Enter, and returns what they typed **as a string**. `print()` displays output. An **f-string** (a string with `f` in front) lets you drop variables straight into text inside `{ }`. Add `:.2f` to show a number with exactly two decimal places, which is perfect for money.

```python
name = input("Your name: ")
hours = float(input("Hours worked: "))
print(f"Thanks {name}, you logged {hours:.1f} hours.")
```

> **Try it:** Your organisation pays a car allowance of $0.88 per kilometre, plus parking. Write a short script with a constant `KM_RATE = 0.88` and variables for kilometres (135) and parking (18.50). Calculate the claim and print it as `Claim: $137.30`.

### Lesson 2.5: Making decisions with if, elif and else

So far every line of your code runs, top to bottom, in order. That's called **sequence**. Real programs need to make choices: approve or decline, warn or continue. That's **selection**, and in Python it's done with `if`.

**`if`** runs a block only when a condition is True:

```python
if amount > 1000:
    print("Needs manager approval")
```

**`if-else`** chooses between two paths:

```python
if has_receipt:
    print("Claim accepted")
else:
    print("Please attach a receipt")
```

**`if-elif-else`** chooses between many paths. Python checks each condition in order and runs **only the first** block whose condition is True. `else` catches everything else. You can have as many `elif` (short for "else if") branches as you need.

```python
if amount <= 0:
    print("Amount must be more than zero")
elif amount <= 1000:
    print("Approved")
elif amount <= 5000:
    print("Needs manager approval")
else:
    print("Needs director approval")
```

Order matters. If you put `amount <= 5000` first, a $50 coffee order would be sent to the manager because 50 is also less than 5000.

**Combining conditions.** Use `and`, `or` and `not` to build more precise rules. Here's a meeting room booking checker (`code/week2/meeting_room_booking.py`):

```python
MAX_PEOPLE = 12

attendees = int(input("How many attendees? "))
needs_video = input("Need video conferencing (y/n)? ").strip().lower() == "y"

if attendees <= 0:
    print("Please enter at least one attendee.")
elif attendees > MAX_PEOPLE:
    print("Too many people for this room - try the Boardroom.")
elif needs_video and attendees > 8:
    print("Approved - but book the large screen as well.")
else:
    print("Booking approved.")
```

Notice `needs_video` is a `bool`. The expression `input(...).strip().lower() == "y"` evaluates to True or False. You'll learn more about `.strip()` and `.lower()` in Week 4; for now, they tidy up what the user typed.

**From pseudocode to Python.** Last week you wrote selection in pseudocode. The translation is close to word-for-word:

```text
IF amount > 1000 THEN
    DISPLAY "Needs manager approval"
ELSE
    DISPLAY "Approved"
ENDIF
```

```python
if amount > 1000:
    print("Needs manager approval")
else:
    print("Approved")
```

> **Try it:** Write a leave request checker. Variables: `days_requested = 6`, `leave_balance = 10`, `has_manager_ok = False`. Rules: if days requested exceed the balance, print "Declined - not enough leave". Otherwise, if more than 5 days are requested **and** the manager hasn't approved, print "Needs manager approval". Otherwise print "Approved". Change the values and test each path.

> **At work:** Every business rule you've ever followed ("if the invoice is over $X, get two signatures") is an if-elif-else waiting to happen. Writing rules as code forces you to spot the gaps, such as what happens at exactly $1000.

### Lesson 2.6: Using library functions with import

You don't have to write everything yourself. Python comes with a large **standard library**: modules of ready-made, tested functions. A **library function** is one of these pre-written functions you can call from your program. To use one, you **import** its module first, usually at the top of your file.

There are three common ways to import:

```python
import math                     # import the whole module; use math.ceil()
from datetime import date       # import one thing; use date.today()
import statistics as stats      # import with a shorter alias; use stats.mean()
```

Some useful standard library modules:

| Module | Useful for | Example |
|---|---|---|
| `math` | Rounding up/down, square roots, pi | `math.ceil(7.2)` gives `8` |
| `datetime` | Today's date, date differences | `datetime.date.today()` |
| `statistics` | Averages and medians | `statistics.mean([1200, 950])` |
| `random` | Generating random values (e.g. for test data or simulations) | `random.choice(["A", "B"])` |
| `os` | Working with files and folders | `os.path.exists("data.txt")` |

Here's `code/week2/library_imports.py`:

```python
import math
import datetime
from datetime import date
import statistics as stats

print(math.ceil(7.2))        # 8 - e.g. boxes of paper to order
today = date.today()
print(today.isoformat())     # e.g. 2026-11-30

invoice_date = datetime.date(2026, 11, 1)
days_since_invoice = (today - invoice_date).days
print(f"Days since invoice: {days_since_invoice}")

weekly_sales = [1200, 950, 1430, 1100]
print(stats.mean(weekly_sales))   # 1170
```

`date.today().isoformat()` gives the date as `YYYY-MM-DD`, the ISO format. We'll use exactly this format to store expense dates.

> **Tip:** To find out what a module offers, search for "python docs" plus the module name (for example, the [datetime documentation](https://docs.python.org/3/library/datetime.html)), or in VS Code hover over a function name to see its help.

> **Try it:** Use `math.ceil()` to work out how many boxes of printer paper to order when the office needs 47 reams and each box holds 5 reams. (Answer should be 10.)

### Lesson 2.7: Commenting your code

A **comment** is a note in your code for humans. Python ignores it completely. Good comments explain **why** the code does something, or summarise **what** a section does, so the next person (including you in six months) can understand it quickly.

**Single-line comments** start with `#`. They can sit on their own line or at the end of a line of code:

```python
# Calculate GST at the current Australian rate
gst = amount * GST_RATE    # GST_RATE is 0.10
```

**Block (multi-line) comments.** Python doesn't have a special block-comment symbol, so there are two common approaches. The first is several consecutive `#` lines:

```python
# Team Expense Tracker
# Records team expenses and calculates totals including GST.
# Author: Priya Shah   Last updated: 2026-11-30
```

The second is a **docstring**: text wrapped in triple quotes `"""`. Docstrings are normally used at the top of a file, or as the first line inside a function, to describe what it does:

```python
"""
Team Expense Tracker
Records team expenses and calculates totals including GST.
"""
```

**Commenting well:**

- Put a header comment at the top of every script: what it does, who wrote it, when.
- Comment each logical section ("Collect the expense details", "Calculate totals").
- Explain the **why** behind anything non-obvious: `# Round up because suppliers only sell whole boxes`.
- Don't state the obvious. `count = count + 1  # add 1 to count` adds nothing.
- Keep comments up to date. A wrong comment is worse than no comment.
- Follow the house rule: a one-line comment directly under every function declaration.

> **Try it:** Open your Hello World script from Week 1 and add a three-line header comment. Then take the meeting room booking example and add a comment above each branch of the `if` statement explaining the business rule.

### Lesson 2.8: Making decisions formally: the weighted decision matrix

Programmers make choices constantly: which IDE, which library, which syntax style. In a workplace you often need to **justify** those choices to others. A **formal decision matrix** is a simple, transparent way to do it:

1. List the **options** you're choosing between.
2. List the **criteria** that matter.
3. Give each criterion a **weight** for how important it is (e.g. 1 = nice to have, 3 = essential).
4. **Score** each option against each criterion (e.g. 0 = poor to 5 = excellent).
5. Multiply each score by its weight and **add up** the totals.
6. The highest total wins. Write a one-sentence conclusion.

**Example 1: unweighted.** This is the style used in the assessment appendix. We're choosing how to end a statement in Python:

| Criteria (0 to 5) | Consistent with style guide | Will run | Looks clean | Total |
|---|---|---|---|---|
| Semicolon (`;`) | 0 | 0 | 5 | 5 |
| End of line (new line) | 5 | 5 | 3 | 13 |
| Ampersand (`&`) | 0 | 0 | 2 | 2 |

Conclusion: the end of the physical line is the best way to end a statement in this project.

**Example 2: weighted.** Now we choose an **indentation style**. Not all criteria are equally important: code that breaks the style guide or doesn't run is a much bigger problem than personal taste. So we add weights.

| Criteria | Weight | 4 spaces | Tab | 2 spaces |
|---|---|---|---|---|
| Consistent with style guide (PEP 8) | 3 | 5 × 3 = 15 | 1 × 3 = 3 | 2 × 3 = 6 |
| Runs without errors | 3 | 5 × 3 = 15 | 5 × 3 = 15 | 5 × 3 = 15 |
| Readable for the team | 2 | 5 × 2 = 10 | 3 × 2 = 6 | 3 × 2 = 6 |
| Supported by VS Code defaults | 1 | 5 × 1 = 5 | 4 × 1 = 4 | 3 × 1 = 3 |
| **Weighted total** | | **45** | **28** | **30** |

Conclusion: 4 spaces per indentation level scores highest (45), so this project uses 4 spaces, and VS Code is set to insert spaces when the Tab key is pressed.

Notice the "Runs without errors" row gives all three options the same score, so it doesn't change the result. That's fine; a criterion still belongs in the matrix if it matters, even when it doesn't separate the options.

> **At work:** The same technique works for choosing a supplier, a software tool or a job offer. Building the matrix in Excel lets you change a weight and instantly see whether the decision still holds.

> **Try it:** Build a weighted matrix (in Word or Excel) choosing a naming style for variables: `snake_case`, `camelCase` or `ALLCAPS`. Use at least three criteria with weights. Which wins?

## Project build: Team Expense Tracker – step 2

This week you'll write the first version of the Expense Tracker. It runs once: it shows a menu, takes one choice, and handles it. (Next week you'll add a loop so the menu repeats.)

**What you need from Week 1:** your GitHub repository cloned to your computer and open in VS Code, plus your requirements list and pseudocode.

**Steps:**

1. In your repo, create a file called `expense_tracker.py`.
2. Add a header comment (what it does, your name, date).
3. Import `datetime`.
4. Create constants: `GST_RATE = 0.10`, `APP_TITLE` and a `DIVIDER` line.
5. Print the menu: 1. Add an expense, 2. List expenses (coming soon), 3. Exit.
6. Use `input()` to get the menu choice.
7. Use `if`/`elif`/`else` to handle each choice. For choice 1, ask for description, category and amount (convert the amount to `float`), get today's date in ISO format, calculate GST and the total including GST, and print a summary.
8. Add a rule using a logical operator: amounts over $1000 need manager approval; amounts of zero or less get a warning.
9. Handle an invalid menu choice with `else`.
10. Comment each section and check PEP 8 naming and spacing.

**Target code** (yours can differ, as long as it meets the requirements; full file at `code/week2/expense_tracker.py`):

```python
# Team Expense Tracker - step 2 (Week 2)
# Single-pass menu: shows the menu once, handles one choice, then ends.
# Later weeks add a loop, functions, data structures and file storage.

import datetime

# Constants (UPPER_CASE by PEP 8 convention)
GST_RATE = 0.10
APP_TITLE = "Team Expense Tracker"
DIVIDER = "-" * 30

# Show the menu
print(DIVIDER)
print(APP_TITLE)
print("1. Add an expense")
print("2. List expenses (coming soon)")
print("3. Exit")
print(DIVIDER)

menu_choice = input("Select option: ")

if menu_choice == "1":
    # Collect the details of one expense
    expense_date = datetime.date.today().isoformat()
    description = input("Description: ")
    category = input("Category (e.g. Travel, Catering): ")
    amount = float(input("Amount excluding GST: $"))

    # Calculate GST and the total including GST
    gst = amount * GST_RATE
    total_inc_gst = amount + gst

    # Confirm the expense back to the user
    print(DIVIDER)
    print(f"Date:        {expense_date}")
    print(f"Description: {description}")
    print(f"Category:    {category}")
    print(f"Amount:      ${amount:.2f}")
    print(f"GST:         ${gst:.2f}")
    print(f"Total:       ${total_inc_gst:.2f}")

    # Simple validation using logical operators
    if amount > 0 and amount <= 1000:
        print("Expense recorded.")
    elif amount > 1000:
        print("Expense recorded - needs manager approval (over $1000).")
    else:
        print("Warning: amount must be more than zero.")
elif menu_choice == "2":
    print("Listing expenses will be added in a later week.")
elif menu_choice == "3":
    print("Goodbye!")
else:
    print("Invalid option - please choose 1, 2 or 3.")
```

**Sample run:**

```text
------------------------------
Team Expense Tracker
1. Add an expense
2. List expenses (coming soon)
3. Exit
------------------------------
Select option: 1
Description: Taxi to client
Category (e.g. Travel, Catering): Travel
Amount excluding GST: $48
------------------------------
Date:        2026-11-30
Description: Taxi to client
Category:    Travel
Amount:      $48.00
GST:         $4.80
Total:       $52.80
Expense recorded.
```

**Test it:** run the script at least four times: once for each menu option, plus one invalid choice (e.g. `9`). For option 1, try an amount of 48, 1500 and 0. Note what happens if you type `abc` as the amount. It crashes with a `ValueError`; you'll fix that next week with `try`/`except`.

**Decision matrix record:** create `decision_matrix.md` (or a Word/Excel file) in your repo using the weighted indentation matrix from Lesson 2.8, with your own scores and a conclusion. An example is in `code/week2/decision_matrix_example.md`.

**Commit your work:**

```text
git add .
git commit -m "Week 2: first expense tracker script and decision matrix"
git push
```

> **Assessment link:** This step rehearses C05, C07, C08, C09, C10, C12 and C13. In your logbook, note two PEP 8 standards you applied and the line numbers where you applied each. That's exactly the evidence C07 asks for.

## Practice with generative AI

Use these prompts in ChatGPT, Copilot or similar for extra practice. **Attempt every exercise yourself first**, then ask for the solution or feedback. Copying a solution teaches you very little, and you'll be coding unassisted in the practical assessment.

1. "Give me a beginner-level Python practice exercise that uses variables, data types, input and print statements, and if-else statements, but avoids loops, functions and any other structures. Make it about a workplace task. Don't show the solution yet."
2. (After you've attempted it) "Here is my solution: [paste your code]. Give me feedback on correctness and on PEP 8 style, but don't rewrite the whole thing for me."
3. "Explain the difference between `=` and `==` in Python with three short workplace examples, then give me a two-question quiz."
4. "How does a weighted decision-making matrix work? Include an example and the advantages and disadvantages."

## Knowledge check

1. Which of these correctly ends a statement in Python? (a) a semicolon (b) a full stop (c) the end of the line (d) a closing curly brace
2. What data type is the value returned by `input()`, even when the user types a number?
3. What is the result of each expression: `17 // 5`, `17 % 5`, `17 / 5`?
4. Name the data type of each value: `42`, `42.0`, `"42"`, `False`.
5. A user enters an amount of 750. Given the code below, what is printed, and why?

```python
if amount > 500:
    print("Tier 2")
elif amount > 100:
    print("Tier 1")
else:
    print("Standard")
```

6. Rewrite this line so it follows PEP 8: `TotalAmount=price*qty`
7. Write the import statement you'd use to call `date.today()` directly (without typing `datetime.` first).
8. In a weighted decision matrix, Option A scores 4 on a criterion with weight 3, and 2 on a criterion with weight 1. What is its weighted total?

## Logbook and reflection

Spend 10 minutes writing in your logbook. These notes will help you answer the short-answer assessment (AT2) in your own words.

- **Q07, Q09, Q10:** In one sentence each, describe three Python data types, what a variable is and what an expression is. Include one example of declaring and assigning a variable.
- **Q08, Q11:** Describe two types of operators and three Python syntax rules, each with a code example.
- **Q16, Q17, Q18:** List three standards from the Organisational Coding Style Guide with examples, and note how comments should be used, with a single-line and a block comment example.
- **Reflection:** Where in your current job could a few lines of if/elif/else logic save time or reduce mistakes? Post your idea in the forum and comment on one classmate's idea.

## Resources

- [Python Syntax (W3Schools)](https://www.w3schools.com/python/python_syntax.asp)
- [Python Variables (W3Schools)](https://www.w3schools.com/python/python_variables.asp)
- [Python Data Types (W3Schools)](https://www.w3schools.com/python/python_datatypes.asp)
- [Python Operators (W3Schools)](https://www.w3schools.com/python/python_operators.asp)
- [Python If...Else (W3Schools)](https://www.w3schools.com/python/python_conditions.asp)
- [Python Comments (W3Schools)](https://www.w3schools.com/python/python_comments.asp)
- [PEP 8 Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Python Modules video (YouTube)](https://youtu.be/XcfxkHrHTVE?si=0hR7IXvtnnMnQPGT)
- [Weighted decision matrix video (YouTube)](https://youtu.be/WpLXbV0jm9c?si=UoDXrky3E_uYKzln)
- [datetime module documentation](https://docs.python.org/3/library/datetime.html)
- Week 2 code examples: `code/week2/` folder

## Facilitator notes

**Knowledge check answers**

1. (c) the end of the line.
2. `str`. It must be converted with `int()` or `float()` before doing maths.
3. `17 // 5` is `3`; `17 % 5` is `2`; `17 / 5` is `3.4`.
4. `int`, `float`, `str`, `bool`.
5. `Tier 2`. Python checks conditions in order and runs only the first True branch; 750 > 500 is True, so the `elif` is never checked even though 750 > 100 is also True.
6. `total_amount = price * qty` (snake_case name, spaces around `=` and `*`).
7. `from datetime import date`
8. (4 × 3) + (2 × 1) = 14.

**Try it answers**

- Lesson 2.1: removing the indentation gives `IndentationError: expected an indented block after 'if' statement on line 2`, pointing at the unindented `print` line.
- Lesson 2.4 (car allowance): 135 × 0.88 + 18.50 = $137.30. Solution in `code/week2/try_it_solutions.py`.
- Lesson 2.5 (leave request): with the given values (6 days, balance 10, no manager OK) the output is "Needs manager approval". Check that students test all three paths. Solution in `code/week2/try_it_solutions.py`.
- Lesson 2.6: `math.ceil(47 / 5)` gives 10.
- Lesson 2.8: any reasonable matrix is fine, as long as it has weights, scores, multiplied totals and a written conclusion. `snake_case` should win when "consistent with style guide" is weighted highly.

**Common misconceptions**

- Forgetting `input()` returns a string, leading to `"10" + "5" = "105"` or `TypeError` when comparing a string to a number. Demonstrate this live; it sticks.
- Using `=` instead of `==` in conditions.
- Writing `if category == "Travel" or "Taxi":`, which is always True because the non-empty string `"Taxi"` counts as True. The correct form is `category == "Travel" or category == "Taxi"`.
- Mixing tabs and spaces when pasting code from websites or AI tools. Show the VS Code status bar setting "Spaces: 4" and "Convert Indentation to Spaces".
- Ordering `elif` conditions from broadest to narrowest so later branches are never reached.
- Thinking a decision matrix needs a "correct" answer. The value is in making the criteria and reasoning visible.

**Timing and delivery tips**

- Working professionals often join the live session tired after work. Keep the demo short and get them typing within 15 minutes.
- In breakout rooms, pair a more confident student with a less confident one, using "driver and navigator" (one types, one directs, swap at half time).
- The decision matrix discussion works well as a live shared spreadsheet; change a weight on screen to show how the result can flip.
- Students on locked-down work laptops may not be able to install linters. Lesson 2.2 doesn't depend on them.
- Remind students to commit and push. Several will forget, and Week 3 builds on this file.
- The project deliberately crashes on non-numeric amounts. Don't fix it this week; it's the motivating example for exceptions in Week 3.
