# Programming Bootcamp: Skills Pre-Test

**ICTPRG302 Apply introductory programming techniques | ICTPRG435 Write scripts for software applications**

## What this is (and isn't)

This pre-test helps **you** work out what you already know, so you can spend your 4 hours a week where they matter most.

- It is **not assessed** and does not count towards your result. You can't fail it.
- A blank or partly finished attempt is a useful result. It tells you and your teacher where to focus.
- Please work on your own and **don't use generative AI**. An honest picture is the whole point.
- You can look things up in the official Python documentation ([docs.python.org](https://docs.python.org/3/)) if that's how you'd normally work.
- **Time:** allow 60–90 minutes. Stop at 90 minutes, even if you haven't finished.

The pre-test has two parts:

1. **Part 1: Self-rating** (5 minutes) covers skills that are hard to test in code, such as pseudocode, tools and testing documents.
2. **Part 2: Coding tasks** (up to 85 minutes) has 12 small tasks. You write each solution inside a function and check your answers with a self-check script.

## Part 1: Self-rating

For each skill, rate yourself honestly:

- **0** = never done it or not sure what it means
- **1** = done it a little, or with help
- **2** = could do it confidently at work today

| # | Skill | Taught in | Rating (0/1/2) |
|---|---|---|---|
| 1 | Turn a written brief into a list of clear requirements | Week 1 | |
| 2 | Write pseudocode using sequence, selection (IF) and iteration (WHILE/FOR) | Week 1 | |
| 3 | Desk-check an algorithm using a trace table | Week 1 | |
| 4 | Install Python, set up VS Code (or another IDE) and create a virtual environment | Week 1 | |
| 5 | Create a GitHub repository, then commit and push changes with Git | Week 1 and Week 6 | |
| 6 | Explain PEP 8 and apply a coding style guide | Week 2 | |
| 7 | Compare options using a weighted decision matrix | Week 2 | |
| 8 | Set a breakpoint in an IDE and inspect variable values while the code is paused | Week 3 | |
| 9 | Read and work with CSV and JSON files, or call a web API, from Python | Week 5 | |
| 10 | Explain how privacy law (e.g. the Privacy Act 1988) affects scripts that handle personal data | Week 5 | |
| 11 | Write a test plan with test cases, expected results and actual results | Week 6 | |
| 12 | Write automated unit tests (e.g. with `unittest`) | Week 6 | |

## Part 2: Coding tasks

### Getting set up

You need Python 3 installed on your computer.

> **Tip:** If you don't have Python installed yet, or don't know how to run a Python file, skip Part 2 and record that in your submission. It's a clear sign to start at Week 1, and that's fine.

1. Download **`pretest.zip`**, attached to this task. [Pre-test files](../../assets/pretest.zip)
2. Unzip it. You'll get a `pretest` folder containing two files:
   - `pretest.py` is the **starter file**, with the 12 functions you'll complete.
   - `check_pretest.py` is the **self-check**, which tests your functions. Keep both files in the same folder.
3. Open the `pretest` folder in VS Code or your usual editor.
4. Open a terminal in that folder and run `python check_pretest.py` (on macOS you may need `python3 check_pretest.py`). At this point every task should show **NOT YET**.
5. Work through the functions in `pretest.py`, replacing each `pass` with your code. Run the self-check as often as you like.

**Rules for your code:**

- Don't change any function names or parameters.
- Each function should **return** its answer, not `print` it, unless the task says otherwise.
- Don't edit `check_pretest.py`.
- Do the tasks in any order. Skip any task that you can't do or that takes you more than about 10 minutes.

### The tasks

| Task | Function | What it does | Skills |
|---|---|---|---|
| 1 | `calculate_gst` | 10% GST on an amount, rounded to 2 decimal places | Variables, operators, expressions |
| 2 | `total_incl_gst` | Amount plus GST | Calling one function from another |
| 3 | `parcel_size` | Size band for a parcel weight | if / elif / else, logical operators |
| 4 | `days_between` | Days between two dates | Importing and using a library |
| 5 | `count_over_limit` | How many amounts are over a limit | for loops, counters |
| 6 | `parse_amount` | Convert text to a number safely | try / except, input validation |
| 7 | `tidy_name` | Clean up a messy name | String methods |
| 8 | `category_totals` | Total amount for each category | Lists, dictionaries |
| 9 | `unique_categories` | Sorted list of distinct categories | Sets, sorting |
| 10 | `parse_expense_line` | Turn a line of a data file into a dictionary | split, parsing, validation |
| 11 | `save_lines` / `load_lines` | Write and read a text file | File I/O, handling missing files |
| 12 | `test_parcel_size` | Write tests for Task 3 | Unit testing with assert |

The full instructions and examples for each task are in the comments (docstrings) under each function in `pretest.py`.

### What the self-check shows

The self-check runs each of your functions against a set of test cases. A task shows **PASS** if every case is correct. Otherwise it shows **NOT YET**, followed by the first problem it found. At the end, it prints a summary by section:

```text
Summary
  Section A (Week 2): 4/4
  Section B (Week 3): 1/2
  Section C (Week 4): 2/3
  Section D (Week 5): 0/2
  Section E (Week 6): 0/1
  Overall: 7/12
```

## Part 3: What your results mean

Use your Part 1 ratings and your Part 2 section scores to plan your weeks.

| Result | What it suggests | What to do in that week |
|---|---|---|
| Section score full, **and** you rated the related skills 2 | You already have these skills | Skim the lessons and do the knowledge check. Put your time into the **Project build** and help others in the forum. |
| Section score partial, **or** related ratings of 1 | You have some of the skills | Work through the lessons, focusing on the topics behind the tasks you missed. |
| Section score 0, **or** related ratings of 0 | These skills are new to you | Work through the week in full. Come to the live workshop if you can. |

Week 1 has no coding section. Use Part 1 items 1–5 for it. If you rated all five as 2, you can move through Week 1 quickly. Still make sure your tools, GitHub account and Expense Tracker repository are set up before Week 2.

> **Watch out:** Even if you score 12/12, you still need to complete **both** assessment tasks (AT1 Practical and AT2 Short Answer) to be found competent. If you believe you already hold these skills from your work, ask your teacher about **Recognition of Prior Learning (RPL)**.

## What to submit

Upload the following to this task so your teacher can tailor support for you:

1. Your Part 1 self-rating table, completed.
2. A screenshot of the **Summary** section from your last self-check run, or a note saying you didn't attempt Part 2.
3. Your `pretest.py` file, finished or not.
4. Optional: one or two sentences about what you hope to get out of this course and how you might use programming at work.
