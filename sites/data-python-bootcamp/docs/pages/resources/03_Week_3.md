# Week 3: Loops, Errors and Debugging

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Read the GeeksforGeeks pages on loops and exception handling. Skim the VS Code Python debugging guide. Make sure last week's Expense Tracker script runs. |
| 2. Live workshop | 60 min | Live online (recorded) | Loops demo, desk-checking a WHILE loop together, try/except for bad input, live debugging with breakpoints |
| 3. Learn & practise | 100 min | Self-paced | Lessons 3.1–3.10: for and while loops, break/continue, iteration in pseudocode, exceptions, debugging techniques |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 3: menu loop, running list of amounts, validated input, breakpoint screenshot |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, logbook entry, forum post: "The bug that took me longest this week" |

## Learning outcomes

By the end of this week you will be able to:

- explain what iteration is and when to use a `for` loop or a `while` loop
- write `for` loops over lists, strings and `range()`
- write condition-controlled and sentinel-controlled `while` loops, and avoid infinite loops
- use nested loops, `break` and `continue`
- combine logical operators (`and`, `or`, `not`) in loop conditions
- write iteration in pseudocode (WHILE/ENDWHILE, FOR EACH) and desk-check it with a trace table
- explain how sequence, selection and iteration work together to solve a problem
- tell the difference between syntax errors, runtime errors (exceptions) and logic errors
- handle exceptions with `try`, `except`, `else` and `finally`, and build input validation loops
- debug code using tracebacks, print statements, logging, `breakpoint()` and VS Code breakpoints, including conditional breakpoints and logpoints
- capture a screenshot of variable values at a breakpoint, which is the evidence required in the practical assessment

## Assessment links

| Code | What it means | Where you practise it this week |
|---|---|---|
| C03 | Develop and document a pseudocode algorithm that includes sequence, selection and iteration | Lesson 3.5, Project build |
| C04 | Desk-check your pseudocode, evaluate decisions and fix logic errors | Lesson 3.5 trace tables |
| C13 | Use sequence, selection and iteration in your script, including logical operators in selection and iteration | Lessons 3.2–3.4, 3.7, Project build |
| C20 | Screenshot of variable content shown with the IDE's breakpoint/debugging features | Lesson 3.10, Project build step 5 |
| Q12 | Describe sequence, selection and iteration and how they help solve problems | Lesson 3.6 |
| Q19 | Why it is important to be able to debug code | Lesson 3.8 |
| Q20 | List and describe three debugging techniques or strategies | Lessons 3.8–3.10 |

## Prepare (before the live workshop)

Allow about 20 minutes.

1. Read [Loops in Python (GeeksforGeeks)](https://www.geeksforgeeks.org/loops-in-python/). Focus on `for`, `while` and loop control statements. Skip anything you find heavy going; we'll cover it in the workshop.
2. Read the first half of [Python Exception Handling (GeeksforGeeks)](https://www.geeksforgeeks.org/python-exception-handling/), up to and including `try`/`except`/`else`/`finally`.
3. Skim the "Basic debugging" section of [Python debugging in VS Code](https://code.visualstudio.com/docs/python/debugging). Don't configure anything yet.
4. Open last week's `expense_tracker.py` in VS Code and run it once. If it doesn't run, post the error message in the forum before the workshop so we can fix it together.

> **Tip:** Download this week's example files from the course page (folder `code/week3`) into your project folder so you can follow along during the live demo.

## Live workshop plan (60 minutes)

| Time | Activity | Who |
|---|---|---|
| 0:00–0:05 | Welcome, check-in, questions from last week | Teacher |
| 0:05–0:20 | Demo: `for` loops over a list of invoices; `while` loop with a budget limit; what an infinite loop looks like and how to stop it (Ctrl+C) | Teacher demos, students code along |
| 0:20–0:30 | Pair activity in breakout rooms: desk-check the "receipts" pseudocode (Lesson 3.5) with a trace table | Students |
| 0:30–0:40 | Demo: crash the Expense Tracker by typing "abc" for an amount, read the traceback, then fix it with `try`/`except` in a validation loop | Teacher demos, students code along |
| 0:40–0:55 | Live debugging: step through `buggy_mileage.py` with breakpoints, the Variables pane, Watch, a conditional breakpoint and a logpoint. Take the C20-style screenshot together. | Teacher demos, students follow |
| 0:55–1:00 | Recap, project build preview, AT2 reminder | Teacher |

## Lessons

### Lesson 3.1 What is iteration?

So far your programs have run each line once, from top to bottom (**sequence**), and sometimes chosen between paths with `if` (**selection**). Real tasks are full of repetition: check every invoice, process every row, keep showing the menu until the user says stop. **Iteration** (also called repetition or looping) means running a block of code more than once.

Python has two kinds of loop:

| Loop | Use it when | Workplace example |
|---|---|---|
| `for` | You have a collection to work through, or you know how many times to repeat | Go through every expense in this list |
| `while` | You repeat until a condition changes, and you don't know in advance how many times | Keep showing the menu until the user picks Exit |

Each pass through a loop is called an **iteration**. Everything indented under the loop line is the **loop body**.

> **At work:** Any time you catch yourself thinking "for each row…" or "keep going until…", you are describing a loop. Copying formulas down a spreadsheet column is iteration done by hand.

### Lesson 3.2 for loops

A `for` loop takes each item from a collection in turn and runs the body once per item.

```python
# A list of invoice amounts (ex GST) from last week
invoice_amounts = [120.00, 45.50, 300.00, 89.95]

total = 0
for amount in invoice_amounts:
    total = total + amount
print("Total invoiced:", round(total, 2))
```

Output: `Total invoiced: 555.45`

Read it aloud as "for each amount in invoice_amounts, add it to the total". The variable `amount` holds a different value on each iteration: 120.0, then 45.5, and so on. The `print` is **not** indented, so it runs once, after the loop finishes.

Strings are collections of characters, so you can loop over them too:

```python
staff_code = "AB-1042"
digit_count = 0
for character in staff_code:
    if character.isdigit():
        digit_count = digit_count + 1
print("Digits in staff code:", digit_count)
```

To repeat a set number of times, use `range()`:

```python
for week_number in range(1, 5):
    print("Preparing report for week", week_number)

# range(start, stop, step): stop is NOT included
for quarter_start_month in range(1, 13, 3):
    print("Quarter starts in month", quarter_start_month)
```

| Call | Produces |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(1, 13, 3)` | 1, 4, 7, 10 |
| `range(10, 0, -2)` | 10, 8, 6, 4, 2 |

> **Watch out:** `range()` stops *before* the stop value. Being off by one (starting at 1 instead of 0, or stopping one short) is one of the most common logic errors in programming. You'll hunt down exactly this bug in Lesson 3.9.

> **Try it:** You have `hours_by_day = [7.5, 9.0, 8.0, 10.25, 6.0]`. Write a `for` loop that counts how many days were **more than** 8 hours, then prints the count. (Expected answer: 2.)

All the examples are in `code/week3/for_loops.py`.

### Lesson 3.3 while loops

A `while` loop keeps running as long as its condition is `True`. It checks the condition **before** each iteration.

**Condition-controlled loop.** This example approves expense claims until the next one would blow the budget. Note the logical operator `and` in the loop condition:

```python
budget_remaining = 500.00
claims = [150.00, 220.00, 90.00, 75.00, 60.00]
index = 0

while index < len(claims) and budget_remaining >= claims[index]:
    budget_remaining = budget_remaining - claims[index]
    print("Approved claim", index + 1, "- budget left:", budget_remaining)
    index = index + 1

print("Stopped at claim", index + 1, "with", budget_remaining, "remaining")
```

The loop stops when *either* we run out of claims *or* the next claim is too big. The order of the two tests matters: `index < len(claims)` is checked first, so we never try to read past the end of the list. Python stops evaluating an `and` as soon as one side is `False`. This is called **short-circuit evaluation**.

**Sentinel-controlled loop.** A **sentinel** is a special value that means "stop". Here the user types 0 when they're finished:

```python
total_hours = 0.0
hours = float(input("Hours worked (0 to finish): "))

while hours != 0:
    total_hours = total_hours + hours
    hours = float(input("Hours worked (0 to finish): "))

print("Total hours this week:", total_hours)
```

Notice the pattern: read the first value **before** the loop, then read the next value as the **last** step inside the loop. This is called a *priming read*.

**Avoiding infinite loops.** A `while` loop runs forever if nothing inside it ever makes the condition `False`. Before you run a `while` loop, ask yourself:

1. What variable(s) does the condition depend on?
2. Does the loop body change at least one of them?
3. Will that change eventually make the condition `False`?

If you do get stuck in an infinite loop, click into the terminal and press **Ctrl+C** to stop the program.

> **Try it:** You save $150 a month towards a $1,000 training course. Write a `while` loop that counts how many months it takes until `saved` is at least 1000. Print the months and the amount saved. (Expected: 7 months, $1050.)

> **At work:** "Keep retrying the upload until it succeeds or we've tried 3 times" is a `while` loop with two conditions joined by `and`: `while not uploaded and attempts < 3:`.

### Lesson 3.4 Nested loops, break and continue

**Nested loops** are loops inside loops. The inner loop runs completely for every single iteration of the outer loop.

```python
staff = ["Priya", "Tom", "Mei"]
days = ["Mon", "Tue", "Wed"]

for person in staff:
    line = person + ":"
    for day in days:
        line = line + " " + day
    print(line)
```

The outer loop runs 3 times and the inner loop runs 3 times *each*, so the inner body runs 9 times in total.

**`continue`** skips the rest of the current iteration and jumps to the next one. Use it to ignore items you don't want to process:

```python
descriptions = ["Taxi", "", "Catering", "   ", "Stationery"]
for description in descriptions:
    if description.strip() == "":
        continue
    print("Processing:", description)
```

**`break`** exits the loop completely. Use it when you've found what you need and there's no point continuing:

```python
purchase_orders = ["PO-100", "PO-101", "PO-205", "PO-300"]
target = "PO-205"
found = False
for order in purchase_orders:
    print("Checking", order)
    if order == target:
        found = True
        break
print("Found" if found else "Not found")
```

The output shows `PO-300` is never checked, because the loop stopped early.

> **Try it:** Using nested loops, print a booking grid for two meeting rooms ("Room A", "Room B") with hourly slots from 9:00 to 12:00, e.g. `Room A - 9:00`. Hint: `range(9, 13)`.

> **Watch out:** `while True:` loops are common and useful (you'll use one for input validation), but they *must* contain a `break` that is guaranteed to be reached eventually.

### Lesson 3.5 Iteration in pseudocode and desk checks

In Week 1 you wrote pseudocode with sequence and selection. Iteration uses two common structures:

```text
WHILE condition
    statements
ENDWHILE

FOR EACH item IN collection
    statements
ENDFOR
```

Indent the body, and always close the loop with ENDWHILE or ENDFOR, just as IF closes with ENDIF.

**Worked example.** Staff enter receipt amounts one at a time, typing 0 to finish. Any receipt over $100 needs manager approval. At the end, show how many receipts there were and the total.

```text
SET total TO 0
SET count TO 0
INPUT amount
WHILE amount <> 0
    IF amount > 100 THEN
        DISPLAY "Needs manager approval: " amount
    ENDIF
    SET total TO total + amount
    SET count TO count + 1
    INPUT amount
ENDWHILE
DISPLAY count " receipts, total " total
```

This one algorithm has all three constructs: **sequence** (the steps in order), **selection** (IF amount > 100) and **iteration** (WHILE amount <> 0).

**Desk check (trace table).** A desk check means running the algorithm by hand with test data, recording every variable change in a **trace table**. Test data: 45, 150, 30, 0.

| Step | amount | amount <> 0? | amount > 100? | total | count | Output |
|---|---|---|---|---|---|---|
| Start | – | – | – | 0 | 0 | |
| Input | 45 | True | False | 45 | 1 | |
| Input | 150 | True | True | 195 | 2 | Needs manager approval: 150 |
| Input | 30 | True | False | 225 | 3 | |
| Input | 0 | False | – | 225 | 3 | 3 receipts, total 225 |

Expected result: 3 receipts, total 225, one approval message. The trace matches, so the algorithm works for this data.

Good desk checks test the edges as well as the normal case:

- What happens if the first value entered is 0? (The loop never runs. Output: 0 receipts, total 0. Is that acceptable?)
- What about exactly 100? (No approval message, because the test is `> 100`. Check the requirement: does "over $100" include 100?)
- What about a negative amount? (The algorithm happily accepts it. That's a logic gap, and you'd add validation.)

Recording a question like these and what you changed in response is exactly what assessment criterion C04 is looking for: evaluating decisions in the algorithm against the requirements, and fixing logic errors.

> **Try it:** Desk-check the budget approval loop from Lesson 3.3 with `budget_remaining = 500` and claims `150, 220, 90, 75, 60`. Use columns for `index`, `claims[index]`, `budget_remaining`, the loop condition and the output. Which claim does it stop at, and how much budget is left? Then run `while_loops.py` to confirm.

> **Assessment link:** In AT1 you must keep a record of your desk check to show your assessor. A neat trace table in Word or Excel, saved in your Git repo, is ideal.

### Lesson 3.6 Putting sequence, selection and iteration together

Every program, however large, is built from three control structures:

| Construct | What it does | How it helps solve problems | Expense Tracker example |
|---|---|---|---|
| Sequence | Runs statements one after another, in order | Breaks a task into ordered steps; the order matters (you must read an amount before you add GST to it) | Read description, then category, then amount, then calculate GST |
| Selection | Chooses which statements run, based on a condition | Lets the program respond differently to different data or user choices | `if choice == "1": ... elif choice == "2": ...` |
| Iteration | Repeats statements while a condition holds, or for each item | Handles any amount of data or repeated interaction without writing the same code many times | `while running:` keeps showing the menu; `for amount in amounts:` adds up the total |

When solving a new problem, ask three questions:

1. **What are the steps, in order?** (sequence)
2. **Where does the program need to make a decision?** (selection)
3. **What needs to happen more than once?** (iteration)

> **At work:** A monthly reconciliation process is a perfect example. *For each* transaction (iteration), *if* it doesn't match the bank statement (selection), add it to the exceptions report. Then total the report and email it (sequence).

### Lesson 3.7 Errors, exceptions and input validation

There are three kinds of error you'll meet:

| Type | When it happens | Example | How you find it |
|---|---|---|---|
| Syntax error | Before the program runs: Python can't understand the code | Missing colon: `if amount > 100` | Python refuses to run and points to the line; VS Code underlines it in red |
| Runtime error (exception) | While the program runs: something impossible is attempted | `float("abc")` | The program crashes with a traceback |
| Logic error | The program runs, but gives the wrong answer | Using `> 100` when the rule was "100 or more" | Testing, desk checks, debugging. Python can't detect these for you. |

**Common exceptions:**

| Exception | Cause | Example |
|---|---|---|
| `ValueError` | Right type, wrong value, e.g. converting text that isn't a number | `int("abc")` |
| `ZeroDivisionError` | Dividing by zero | `total / 0` |
| `FileNotFoundError` | Opening a file that doesn't exist | `open("missing.txt")` |
| `KeyError` | Looking up a dictionary key that isn't there | `rates["luxury"]` |
| `IndexError` | Reading a list position that doesn't exist | `amounts[5]` on a 3-item list |

Run `code/week3/exceptions_demo.py` to see each one in action.

**Handling exceptions with try/except.** Rather than letting the program crash, you can *try* something risky and *catch* the exception if it happens:

```python
for text in ["250", "two hundred"]:
    try:
        value = float(text)
    except ValueError:
        print(f"'{text}' is not a number")
    else:
        print(f"Converted '{text}' to {value}")
    finally:
        print("Finished checking", repr(text))
```

| Block | Runs when |
|---|---|
| `try` | Always: this is the code that might fail |
| `except SomeError` | Only if that exception happened in the `try` block |
| `else` | Only if **no** exception happened |
| `finally` | Always, last, whether or not there was an exception. Used for clean-up such as closing files. |

> **Watch out:** Catch *specific* exceptions (`except ValueError:`), not everything (`except:`). A bare `except:` also hides your own bugs and makes debugging much harder.

**Input validation loops.** Users mistype things. Combine `while True`, `try`/`except` and `if` to keep asking until the input is valid:

```python
while True:
    entry = input("Amount (ex GST): $")
    try:
        amount = float(entry)
    except ValueError:
        print("Please enter a number, e.g. 45.50")
        continue
    if amount < 0:
        print("Amount cannot be negative")
        continue
    break

print("Accepted amount:", amount)
```

Walk through it: if the conversion fails, we print a message and `continue` (ask again). If it's negative, same again. Only a valid number reaches `break`. This exact pattern goes into your Expense Tracker this week.

> **Try it:** Write a validation loop that asks for the number of attendees for a catered meeting. It must be a whole number (`int`) from 1 to 50. Use `or` in your range check. Test it with `ten`, `0`, `75` and `12`.

### Lesson 3.8 Why debugging matters, and techniques that work

**Debugging** is finding and fixing the cause of an error. It matters because:

- code rarely works perfectly first time, and logic errors in particular produce wrong answers *silently*. In a business, that might mean incorrect invoices, pay or reports.
- understanding *why* something failed is how you fix it properly rather than patching symptoms
- fixing bugs before users find them protects the organisation's reputation, money and data, and saves time later

**Technique 1: read the traceback.** When Python crashes it prints a traceback. Read it **from the bottom up**:

```text
Traceback (most recent call last):
  File "expense_tracker.py", line 27, in <module>
    amount = float(entry)
             ^^^^^^^^^^^^
ValueError: could not convert string to float: 'abc'
```

The last line tells you *what* went wrong (`ValueError` and why). The line above tells you *where* (file, line 27, and the code itself). Start there.

**Technique 2: print debugging.** Temporarily add `print()` statements to show variable values as the program runs, e.g. `print("DEBUG total =", total)`. It's quick and works anywhere. Remember to remove them afterwards.

**Technique 3: logging.** Python's `logging` module is a more professional version of print debugging. You can switch debug messages on or off with one setting instead of deleting lines:

```python
import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")

amounts = [120.0, 45.5, 300.0]
total = 0
for amount in amounts:
    total = total + amount
    logging.debug("added %s, running total now %s", amount, total)

logging.info("Final total: %s", total)
```

Change `level=logging.DEBUG` to `level=logging.INFO` and the debug lines disappear.

**Technique 4: rubber-duck debugging.** Explain your code, line by line, out loud, to a colleague, a pet or literally a rubber duck. Saying what each line *should* do often reveals where it doesn't. It sounds silly, and it works remarkably often.

**Technique 5: desk checking / tracing.** The trace tables from Lesson 3.5 work on Python code too.

**Technique 6: breakpoints and stepping (the debugger).** This is the most powerful technique, and it's covered in Lessons 3.9 and 3.10. A **breakpoint** pauses the program on a chosen line so you can inspect every variable's value, then step through the code one line at a time.

You can even pause from inside the code with the built-in `breakpoint()` function, which opens Python's text debugger `pdb`. At the `(Pdb)` prompt, type `p total` to print a variable, `n` to run the next line, `c` to continue and `q` to quit. VS Code's visual debugger does the same thing with buttons, so most people prefer it.

### Lesson 3.9 Using the VS Code debugger

Open `code/week3/buggy_mileage.py`. It should pay $0.88 per km for each trip over 0 km. For the trips `[40, 0, 25, 45, 0]` it should report **3 trips** and **$96.80**. Instead it says 4 trips and $39.60. Let's find out why.

**Setting a breakpoint.** Click in the gutter just to the left of a line number (on the line `km = trip_kms[i]`). A red dot appears.

**Starting the debugger.** Press **F5** (or Run > Start Debugging) and choose **Python Debugger: Debug Python File** if asked. The program runs until it reaches the breakpoint, then pauses. The current line is highlighted in yellow.

**Debug toolbar controls:**

| Button | Key | What it does |
|---|---|---|
| Continue | F5 | Run until the next breakpoint |
| Step Over | F10 | Run the current line and move to the next one (without going inside function calls) |
| Step Into | F11 | If the current line calls a function, go inside it |
| Step Out | Shift+F11 | Finish the current function and return to the line that called it |
| Restart | Ctrl+Shift+F5 (Cmd+Shift+F5 on Mac) | Start again from the beginning |
| Stop | Shift+F5 | End the debugging session |

**Panes on the left (Run and Debug view):**

- **Variables:** shows every variable and its current value. Expand lists to see their items.
- **Watch:** click **+** and type a variable or expression (e.g. `total_km * RATE_PER_KM`) to keep an eye on it as you step.
- **Call Stack:** shows which function you're in, which becomes useful from Week 4.

Now step through with **F10** and watch the Variables pane:

1. On the first pause, `i` is **1**, not 0. The first trip (40 km) has been skipped. **Bug 1:** `range(1, len(trip_kms))` should start at 0.
2. Step past `total_km = km`. `total_km` *becomes* the current km instead of adding to it. **Bug 2:** it should be `total_km = total_km + km`.
3. When `km` is 0, `trip_count` still goes up. **Bug 3:** `trip_count = trip_count + 1` is indented at the wrong level, so it is outside the `if`.

Fix the three bugs and re-run. You should see 3 trips and $96.80 (compare with `fixed_mileage.py`).

> **Tip:** Logic errors don't produce error messages, so the debugger is often the *only* way to see exactly where the program's behaviour stops matching your expectations.

### Lesson 3.10 Complex breakpoints, and capturing your screenshot

Plain breakpoints stop every time. When a loop runs hundreds of times, you need something smarter. Right-click the red dot (or right-click the gutter) to find these options:

- **Conditional breakpoint (Expression):** pauses only when an expression is true. Example: on the line `km = trip_kms[i]`, set the condition `i == 3` to jump straight to the fourth trip. In a real expense file you might use `amount > 1000` to stop only on unusually large claims.
- **Hit count:** pauses only after the line has been reached a set number of times, e.g. `5`.
- **Logpoint:** doesn't pause at all. It prints a message to the Debug Console, like a print statement you don't have to add to the code. Use braces for variables, e.g. `trip {i}: km={km}, total={total_km}`. Logpoints show as a red diamond.

**Capturing the variable screenshot (assessment criterion C20).** In AT1 you must provide a screenshot showing variable content displayed using the IDE's breakpoint/debugging features. Practise it now so it's routine on the day:

1. Set a breakpoint (ideally a conditional one) somewhere interesting, such as inside your loop.
2. Press F5 and let the program pause on your breakpoint.
3. Make sure the **Variables** pane is visible and expanded, so the values can be read. Add a **Watch** expression too if you like.
4. Take the screenshot. On **Windows**, press **Windows + Shift + S**, drag around the VS Code window, then click the notification to open Snipping Tool and choose **Save** (Ctrl+S). On **macOS**, press **Cmd + Shift + 4**, then press **Space** and click the VS Code window; the image saves to your Desktop.
5. Rename the file meaningfully, e.g. `debug_breakpoint_amounts.png`, and move it into your project folder (your Git repo), e.g. a `docs` subfolder.
6. Make sure the screenshot shows: the highlighted paused line, the breakpoint marker, and readable variable names and values.

> **Assessment link:** A screenshot of just the code is not enough. The assessor needs to see variable *values* displayed by the debugger while the program is paused.

## Project build: Team Expense Tracker – step 3

Last week your script added **one** expense and then finished. This week it becomes a proper menu-driven program. Allow 45 minutes.

**Goal:** the menu repeats until the user chooses Exit; every valid amount entered is kept in a list; the user can list amounts and see the running total including GST; bad amounts are rejected without crashing.

**Steps:**

1. **Update your pseudocode first** (C03). Add a WHILE loop around the menu and a validation loop around the amount input. Desk-check it with at least one invalid amount and one negative amount (C04). Save the pseudocode and trace table in your repo.
2. **Add the data structure and loop control** near the top of the script, below your imports and `GST_RATE` constant:

```python
amounts = []                   # amounts (ex GST) entered this session
running = True                 # controls the main menu loop
```

3. **Wrap the menu in a `while running:` loop.** Indent your existing menu printing, `input` and `if`/`elif` code one level inside it. Menu options this week:

```text
1. Add an expense
2. List amounts entered
3. Show total including GST
4. Exit
```

4. **Replace the plain amount input with a validation loop** (from Lesson 3.7), then `amounts.append(amount)`.
5. **Option 2** uses a `for` loop to number and print each amount; option 3 uses a `for` loop to total the list, then applies the GST formula `total_ex_gst * (1 + GST_RATE)`; option 4 sets `running = False`; anything else prints "Invalid option".
6. **Debug and capture:** set a conditional breakpoint inside option 3's loop (e.g. `amount > 100`), add a few expenses, choose option 3, and take your Variables-pane screenshot as in Lesson 3.10. Save it in your repo as `docs/week3_breakpoint.png`.
7. **Commit and push:** `git add .` then `git commit -m "Week 3: menu loop, input validation, debugging screenshot"` then `git push`.

**Target code.** Try it yourself first. If you get stuck, compare with this version (also in `code/week3/expense_tracker.py`):

```python
# Team Expense Tracker - step 3 (Week 3)
# Adds a menu loop, a running list of amounts and input validation.
import datetime

GST_RATE = 0.10                # GST is 10% in Australia
LINE = "-" * 30

amounts = []                   # amounts (ex GST) entered this session
running = True                 # controls the main menu loop

while running:
    print(LINE)
    print("Team Expense Tracker")
    print("1. Add an expense")
    print("2. List amounts entered")
    print("3. Show total including GST")
    print("4. Exit")
    choice = input("Select option: ").strip()
    print(LINE)

    if choice == "1":
        today = datetime.date.today().isoformat()
        description = input("Description: ").strip()
        category = input("Category: ").strip()

        # keep asking until we get a valid, non-negative number
        while True:
            entry = input("Amount (ex GST): $")
            try:
                amount = float(entry)
            except ValueError:
                print("Please enter a number, e.g. 45.50")
                continue
            if amount < 0:
                print("Amount cannot be negative")
                continue
            break

        amounts.append(amount)
        gst = amount * GST_RATE
        print(f"Added {today} | {description} | {category} | ${amount:.2f}")
        print(f"GST: ${gst:.2f}  Total incl GST: ${amount + gst:.2f}")

    elif choice == "2":
        if len(amounts) == 0:
            print("No expenses entered yet")
        else:
            # number each amount in the order it was entered
            for position in range(len(amounts)):
                print(f"{position + 1}. ${amounts[position]:.2f}")

    elif choice == "3":
        total_ex_gst = 0.0
        for amount in amounts:
            total_ex_gst = total_ex_gst + amount
        total_inc_gst = total_ex_gst * (1 + GST_RATE)
        print(f"{len(amounts)} expense(s)")
        print(f"Total ex GST:   ${total_ex_gst:.2f}")
        print(f"Total incl GST: ${total_inc_gst:.2f}")

    elif choice == "4":
        running = False
        print("Goodbye!")

    else:
        print("Invalid option, please choose 1-4")
```

**Test it** with this sequence: add "Taxi to client" / Travel / `abc` / `-10` / `45.50`; add "Sandwiches" / Catering / `120`; list (option 2); total (option 3). You should see $165.50 ex GST and $182.05 incl GST. Then try option `7`, then exit.

> **Tip:** Only the amounts are kept this week, and they disappear when the program closes. In Week 4 you'll store whole expenses (date, description, category, amount) as dictionaries, and in Week 5 you'll save them to a file.

## Practice with generative AI

**Attempt first, then ask.** Use AI to generate practice and to give feedback on work you've already attempted, not to write your solutions. The skills have to be yours on assessment day.

1. **Combined constructs problem:** "Give me a simple workplace problem I can use to practise algorithmic problem solving in pseudocode, then later develop in Python. The problem must need a combination of sequence, selection and iteration in its algorithm and give me the opportunity to use exception handling. Don't give me the solution. I'll ask for it after I've attempted my own."
2. **Feedback on your algorithm:** "Give me feedback on my pseudocode solution, including any logic errors or edge cases I've missed: (paste your pseudocode)"
3. **Debugging practice:** "Give me a Python script that contains 3 to 5 runtime and/or logic errors so I can practise debugging with breakpoints, stepping and examining variables. Include a list of the ways the script is not behaving as expected, but don't tell me what is causing the errors."
4. **Loop drills:** "Give me a few simple exercises with brief explanations to practise loops in Python, covering while loops, for loops, nested loops and break/continue. Use workplace examples and don't include the answers."

## Knowledge check

1. You need to keep asking a user for a password until they enter the correct one. Which loop is the better fit? (a) `for` loop (b) `while` loop (c) nested `for` loop. Briefly explain why.
2. What values does `range(2, 10, 3)` produce?
3. What is the difference between `break` and `continue` inside a loop?
4. Name the exception raised by each line: (a) `int("twelve")` (b) `{"travel": 50}["meals"]` (c) `[10, 20][2]`
5. In one sentence each, explain a syntax error, a runtime error and a logic error, with an example of each.
6. In a `try`/`except`/`else`/`finally` statement, when does the `else` block run? (a) Always (b) Only when an exception occurred (c) Only when no exception occurred (d) Only after `finally`
7. What is a conditional breakpoint, and give one situation where it would save you time compared with a normal breakpoint.
8. Identify where sequence, selection and iteration are used in this week's version of the Expense Tracker.

## Logbook and reflection

Spend about 10 minutes writing in your logbook. Keep notes in your own words: they become the raw material for your AT2 answers (especially Q12, Q19 and Q20).

- Describe sequence, selection and iteration in your own words, with an example of each from this week's code. (Q12)
- Why is debugging an important skill for a programmer, and what could go wrong in a workplace if bugs aren't found? (Q19)
- List three debugging techniques you used or saw this week, and one sentence on how each works. (Q20)
- What was the hardest bug you hit this week, how did you find it, and what would you do differently next time?

Then post a short reply in the forum thread "The bug that took me longest this week".

## Resources

- [Loops in Python – GeeksforGeeks](https://www.geeksforgeeks.org/loops-in-python/)
- [Python Exception Handling – GeeksforGeeks](https://www.geeksforgeeks.org/python-exception-handling/)
- [Python debugging in VS Code – Visual Studio Code docs](https://code.visualstudio.com/docs/python/debugging)
- [Debugging in VS Code (breakpoints, logpoints, conditional breakpoints)](https://code.visualstudio.com/docs/editor/debugging)
- [W3Schools: Python While Loops](https://www.w3schools.com/python/python_while_loops.asp) and [Python For Loops](https://www.w3schools.com/python/python_for_loops.asp)
- [W3Schools: Python Try Except](https://www.w3schools.com/python/python_try_except.asp)
- [Python docs: Errors and Exceptions tutorial](https://docs.python.org/3/tutorial/errors.html)
- [Python docs: logging HOWTO](https://docs.python.org/3/howto/logging.html)
- Example code for this week: `code/week3/` (for_loops.py, while_loops.py, sentinel_loop.py, nested_and_control.py, exceptions_demo.py, validate_amount.py, logging_demo.py, buggy_mileage.py, fixed_mileage.py, tryit_solutions.py, tryit_attendees.py, expense_tracker.py)

## Facilitator notes

**Knowledge check answers**

1. (b) `while`, because you don't know in advance how many attempts it will take. The loop repeats until a condition (correct password) changes.
2. 2, 5, 8 (stop value 10 is excluded).
3. `break` exits the loop entirely; `continue` skips the rest of the current iteration and moves on to the next one.
4. (a) `ValueError` (b) `KeyError` (c) `IndexError`
5. Syntax: code that breaks the language rules so it can't run, e.g. missing colon after `if`. Runtime: an error while running that raises an exception, e.g. `float("abc")` or dividing by zero. Logic: the program runs but gives wrong results, e.g. overwriting a total instead of adding to it.
6. (c) Only when no exception occurred.
7. A breakpoint that pauses only when an expression is true. Example: a loop over 500 expenses where only claims over $1,000 behave strangely; set the condition `amount > 1000` instead of pressing Continue hundreds of times.
8. Sequence: reading description, category and amount in order, then calculating GST. Selection: `if`/`elif` on the menu choice; `if amount < 0`. Iteration: `while running:` menu loop; `while True:` validation loop; `for` loops in options 2 and 3.

**Try it answers**

- 3.2: count = 2 (9.0 and 10.25; 8.0 is not *more than* 8). Watch for students using `>=`, which gives 3. A good conversation about reading requirements precisely. See `tryit_solutions.py`.
- 3.3: 7 months, $1050. Some students write `while saved <= 1000`, which gives the same answer here but differs at exactly 1000; discuss.
- 3.4: 8 lines, Room A 9:00–12:00 then Room B 9:00–12:00. `range(9, 13)` is the off-by-one learning point.
- 3.5 desk check: approves claims 1–3 (150, 220, 90), budget goes 500 → 350 → 130 → 40; stops at claim 4 (75 > 40) with $40 remaining. Matches `while_loops.py` output.
- 3.7: see `tryit_attendees.py`; condition `attendees < 1 or attendees > 50`. Students often write `attendees < 1 and attendees > 50` (never true), which is a great logical-operator teaching moment.

**Common misconceptions**

- Thinking a `while` condition is checked continuously. It is only checked at the top of each iteration.
- Putting the "after the loop" code inside the loop by indenting it (e.g. printing the total every iteration).
- Forgetting the second `input()` in a sentinel loop, causing an infinite loop. Show Ctrl+C early so nobody panics.
- Using a bare `except:`. Insist on naming the exception.
- Believing that "no error message" means "no bug". Use the mileage example to show that logic errors are silent.
- Students on macOS sometimes see the debugger stop in library code when using Step Into on `print()`. Tell them to use Step Out (Shift+F11), or set `"justMyCode": true` (the default) if they've changed it.

**Timing tips**

- The live debugging segment is the most valuable part of the workshop. Protect its 15 minutes even if the loops demo runs long; loops are well covered in the self-paced lessons.
- Have every student actually take the breakpoint screenshot during the workshop (or before the end of the week) and post it to the forum. This de-risks criterion C20 on assessment day.
- Students with Week 2 scripts that don't run: give them `code/week3/expense_tracker.py` to start from rather than losing the week.
- If time is short, Lesson 3.8's logging section and the hit-count breakpoint can be treated as extension material.
