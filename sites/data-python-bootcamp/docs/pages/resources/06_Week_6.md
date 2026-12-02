# Week 6: Testing, SDLC and Assessment Readiness

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Watch two short videos: types of testing and the software development life cycle (SDLC). Make sure your Expense Tracker from Week 5 runs. |
| 2. Live workshop | 60 min | Live online (recorded) | Live demo of `unittest`, building a test plan in Excel with a formula test case, Git submission walkthrough, AT1 readiness Q&A |
| 3. Learn & practise | 100 min | Self-paced | Lessons 6.1–6.7: testing types, unit tests, test plans, reviewing to procedure, README, SDLC, presenting and feedback, Git submission |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 6: unit tests, test plan, review, README, peer feedback, final commit |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, final logbook entry, AT2 check, book a dry run |

## Learning outcomes

By the end of this week you will be able to:

- explain why software is tested and describe the common types of testing
- write and run automated unit tests in Python using the `unittest` module
- design a test plan from a list of requirements, including a test case based on a mathematical formula, using the table features of Excel or Word
- execute a test plan and record the results accurately
- review, debug and document a script by following an organisational procedure
- write a useful README file
- describe the stages of the software development life cycle for a small application
- present your work, take feedback professionally and act on it
- commit, push and submit your work using Git and GitHub
- check that you are ready for both assessment tasks

## Assessment links

| Code | What it means | Where you practise it this week |
|---|---|---|
| C17 | Your app meets the specification, with at least one requirement met by a mathematical formula | Project build: the GST total (amount × 1.1) |
| C18 | A test plan built in a digital tool (Word/Excel table features), based on requirements, with at least one formula test case | Lesson 6.3, Project build |
| C19 | Reading and critically analysing your script while reviewing, testing, debugging and documenting it, following the organisational procedure and your test plan | Lesson 6.4, Project build |
| C20 | A screenshot of variable values at a breakpoint in your IDE | Revisited from Week 3, captured again during testing |
| C21 | Presenting your app to the assessor and getting feedback on at least one improvement | Lesson 6.6, peer review in Project build |
| C22 | Updating your app based on feedback and presenting it again for sign-off | Lesson 6.6, Project build |
| C23 | Saving and submitting your work correctly | Lesson 6.7 (Git and LMS submission) |
| Q14 | The stages of developing a small application (SDLC) | Lesson 6.5 |
| Q21 | The process you used to test your application | Lessons 6.2–6.3 |

## Prepare (before the live workshop)

Spend about 20 minutes on these before the live session.

1. Watch the video on the types of software testing: [Software testing types (YouTube)](https://youtu.be/YaXJeUkBe4Y?si=hRuz61g39apUFxaX). As you watch, jot down three types of testing and one sentence on each.
2. Watch the video on the software development life cycle: [SDLC overview (YouTube)](https://youtu.be/Fi3_BjVzpqk?si=DO5zIHbt-qnIAnq9). Note the stages in order.
3. Open your Expense Tracker project in VS Code and run it once. If something is broken from last week, note the error and bring it to the workshop. Broken code is perfect for a testing week.
4. Check that you can log in to GitHub and that your Expense Tracker repo is there with your Week 5 commit.

> **Tip:** If you only have 10 minutes, watch the SDLC video and run your project. The testing video is covered again in the workshop.

## Live workshop plan (60 minutes)

| Time | Activity | Who leads |
|---|---|---|
| 0:00–0:05 | Welcome, where we are, what's left before the assessments | Teacher |
| 0:05–0:12 | Why test? Quick poll: "What's the worst software bug you've seen at work?" Types of testing, mapped to examples from the poll | Teacher + class |
| 0:12–0:27 | Live demo: pulling calculations out into pure functions, writing `unittest` tests, running `python -m unittest -v`, breaking a function on purpose and watching a test fail | Teacher, students follow along |
| 0:27–0:40 | Live demo: building a test plan in Excel from the Expense Tracker requirements. Format as a table, add a formula column for expected GST totals, record actual results and pass/fail | Teacher, students follow along |
| 0:40–0:47 | SDLC in five minutes: where testing fits, waterfall vs agile, how AT1 follows the SDLC | Teacher |
| 0:47–0:53 | Git submission walkthrough: status, add, commit, push, check on GitHub, submit the link in the LMS | Teacher |
| 0:53–1:00 | AT1 readiness: what happens on the day, questions, book your dry run | Class Q&A |

## Lessons

### Lesson 6.1 Why we test, and the types of testing

Testing is how we find out whether software does what it is supposed to do **before** the people relying on it find out it doesn't. A bug caught on your own laptop costs a few minutes. The same bug found by a customer, after a payroll run or an invoice batch, can cost days of clean-up and a lot of trust.

Testing answers two questions:

- **Verification:** did we build it right? (Does the code behave as designed?)
- **Validation:** did we build the right thing? (Does it meet the user's real need?)

**The common levels of testing**

| Type | What is tested | Who usually does it | Expense Tracker example |
|---|---|---|---|
| Unit testing | One small piece, such as a single function, in isolation | Developer, usually automated | Does `calculate_gst(100)` return `10.0`? |
| Integration testing | Several pieces working together | Developer or tester | Does adding an expense also write the correct line to `expenses.txt`? |
| System testing | The whole application, end to end, against the requirements | Tester | Start the program, add three expenses, view totals, search, exit, restart: is everything still there? |
| User acceptance testing (UAT) | Whether the app meets the business need, done by real users | The client or end users | The office manager uses it for a week and signs off |
| Regression testing | Re-running earlier tests after a change, to make sure nothing that used to work is now broken | Developer or tester, often automated | After adding the "close period" option, re-run all the unit tests |

**Other ways to describe testing**

- **Black-box testing:** you test only inputs and outputs, without looking at the code. "If I enter 50 for amount, the total incl. GST shows 55.00." Your test plan is mostly black-box.
- **White-box testing:** you use your knowledge of the code to design tests, for example making sure every branch of an `if`/`elif` gets exercised. Unit tests are often white-box.
- **Manual testing:** a person follows the steps and checks the results. Flexible, but slow and easy to skip.
- **Automated testing:** code that tests code. Fast, repeatable and perfect for regression testing, but someone has to write and maintain the tests.

**Good test cases include edge cases**

Most bugs hide at the edges. For any input, test:

- a **normal** value (amount = 45.50)
- a **boundary** value (amount = 0, an empty list, the first or last item)
- an **invalid** value (amount = "abc", amount = -5, a blank search term)

> **At work:** Think about a system you use daily: a timesheet portal, a CRM, a finance system. When it was last upgraded, was something that used to work suddenly broken? That's a regression. Somebody didn't re-run the old tests.

> **Try it:** For the Expense Tracker requirement "Search expenses by a word in the description (not case-sensitive)", write down one normal, one boundary and one invalid test input, plus the result you'd expect for each.

### Lesson 6.2 Writing unit tests with unittest

Python includes a testing framework in its standard library called `unittest`, so there's nothing to install.

**Step 1: Make your code testable**

Functions that call `input()` and `print()`, or read files, are hard to test automatically. The fix is to separate **calculations** from **input/output**. A function that takes values in and returns a result, without printing, asking or saving anything, is called a **pure function**, and it's easy to test.

Here is a module containing the Expense Tracker's calculation functions (`code/week6/expense_calcs.py`):

```python
"""Pure calculation functions for the Team Expense Tracker.

These functions do not use input(), print() or files, which makes them
easy to unit test. The main expense_tracker.py script can import them.
"""

GST_RATE = 0.10


def calculate_gst(amount):
    """Return the GST payable on an amount (ex-GST), rounded to cents."""
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return round(amount * GST_RATE, 2)


def total_incl_gst(expenses):
    """Return the grand total of all expenses including GST."""
    total_ex_gst = 0.0
    for expense in expenses:
        total_ex_gst += expense["amount"]
    return round(total_ex_gst * (1 + GST_RATE), 2)


def category_totals(expenses):
    """Return a dictionary of category name -> total amount (ex-GST)."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0.0) + expense["amount"]
    return totals


def search_expenses(expenses, term):
    """Return expenses whose description contains term (not case-sensitive)."""
    term = term.strip().lower()
    if term == "":
        return []
    return [e for e in expenses if term in e["description"].lower()]


def parse_expense_line(line):
    """Convert one 'date|description|category|amount' line to a dict, or None."""
    parts = line.strip().split("|")
    if len(parts) != 4:
        return None
    date, description, category, amount_text = parts
    try:
        amount = float(amount_text)
    except ValueError:
        return None
    return {
        "date": date,
        "description": description,
        "category": category,
        "amount": amount,
    }
```

Your main script then uses them with `from expense_calcs import total_incl_gst, category_totals` and so on. The menu, `input()` and `print()` calls stay in the main script.

**Step 2: Write a test file**

By convention, test files start with `test_`. Each test is a method that starts with `test_` inside a class that inherits from `unittest.TestCase`.

```python
"""Unit tests for expense_calcs.py. Run with: python -m unittest -v"""

import unittest

from expense_calcs import (
    calculate_gst,
    category_totals,
    parse_expense_line,
    search_expenses,
    total_incl_gst,
)


class TestCalculateGst(unittest.TestCase):
    """Tests for calculate_gst()."""

    def test_gst_on_whole_number(self):
        self.assertEqual(calculate_gst(100), 10.0)

    def test_gst_on_cents(self):
        self.assertAlmostEqual(calculate_gst(45.50), 4.55, places=2)

    def test_gst_on_zero(self):
        self.assertEqual(calculate_gst(0), 0.0)

    def test_negative_amount_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_gst(-5)


class TestExpenseListFunctions(unittest.TestCase):
    """Tests for functions that work on a list of expense dictionaries."""

    def setUp(self):
        # runs before EVERY test, so each test gets a fresh copy of the data
        self.expenses = [
            {"date": "2026-11-02", "description": "Taxi to airport",
             "category": "Travel", "amount": 62.40},
            {"date": "2026-11-03", "description": "Team lunch",
             "category": "Catering", "amount": 120.00},
            {"date": "2026-11-05", "description": "Taxi home",
             "category": "Travel", "amount": 37.60},
        ]

    def test_total_incl_gst(self):
        # (62.40 + 120.00 + 37.60) * 1.1 = 242.00
        self.assertAlmostEqual(total_incl_gst(self.expenses), 242.00, places=2)

    def test_category_totals(self):
        totals = category_totals(self.expenses)
        self.assertAlmostEqual(totals["Travel"], 100.00, places=2)
        self.assertAlmostEqual(totals["Catering"], 120.00, places=2)
        self.assertEqual(len(totals), 2)

    def test_search_is_not_case_sensitive(self):
        results = search_expenses(self.expenses, "TAXI")
        self.assertEqual(len(results), 2)

    def test_search_blank_term_returns_nothing(self):
        self.assertFalse(search_expenses(self.expenses, "   "))


if __name__ == "__main__":
    unittest.main()
```

The full version in `code/week6/test_expense_calcs.py` has 14 tests, including tests for `parse_expense_line()`.

**The assertions you'll use most**

| Assertion | Passes when | Example |
|---|---|---|
| `assertEqual(a, b)` | `a == b` | `self.assertEqual(calculate_gst(100), 10.0)` |
| `assertAlmostEqual(a, b, places=2)` | `a` and `b` are equal when rounded to 2 decimal places | Money and other float results |
| `assertTrue(x)` / `assertFalse(x)` | `x` is truthy / falsy | `self.assertFalse(search_expenses(data, ""))` |
| `assertIsNone(x)` | `x is None` | Invalid line returns `None` |
| `assertIn(a, b)` | `a in b` | `self.assertIn("Travel", totals)` |
| `assertRaises(Error)` | The code inside the `with` block raises that error | Negative amount raises `ValueError` |

> **Watch out:** Never compare money calculations with `assertEqual` unless the result has been rounded. Floats are stored in binary, so `0.1 + 0.2` is `0.30000000000000004`. Use `assertAlmostEqual(..., places=2)` for dollars and cents.

**What setUp() does**

`setUp()` runs before **each** test method. Use it to create sample data that several tests need. Because it runs fresh every time, one test changing the list can't break another test. (There is also `tearDown()`, which runs after each test, for clean-up such as deleting a temporary file.)

**Step 3: Run the tests**

Open a terminal in VS Code, in the folder that holds both files, with your virtual environment active:

```text
python -m unittest -v
```

The `-v` (verbose) flag lists every test by name. You should see:

```text
test_gst_on_cents (test_expense_calcs.TestCalculateGst.test_gst_on_cents) ... ok
test_gst_on_whole_number (test_expense_calcs.TestCalculateGst.test_gst_on_whole_number) ... ok
...
----------------------------------------------------------------------
Ran 14 tests in 0.000s

OK
```

If a test fails you'll see `FAIL` with the expected and actual values, which tells you exactly where to start debugging. You can also run tests from VS Code's **Testing** panel (the flask icon): choose **Configure Python Tests**, select **unittest** and the folder, then click the run button.

> **Try it:** Break the code on purpose. In `expense_calcs.py` change `GST_RATE = 0.10` to `GST_RATE = 0.01` and re-run the tests. Which tests fail, and what does the message tell you? Change it back and confirm everything passes again. You've just done a regression test.

> **Try it:** Open `code/week6/timesheet.py`. It contains `hours_worked(start_hour, end_hour, break_minutes=0)`. Write `test_timesheet.py` with at least four tests: a normal day with a break, a day with no break, an end time before the start time (should raise `ValueError`) and one more edge case of your choice.

> **At work:** Even if you never become a full-time developer, the habit transfers. When you build an Excel model, a Power Query or an automation, keep a little sheet of "known inputs → expected outputs" and check them every time you change it. That's unit testing without Python.

### Lesson 6.3 Designing and executing a test plan

Unit tests check functions. A **test plan** checks that the whole application meets its **requirements**, and it is a document a manager, client or assessor can read. In AT1 you'll write one using the template from the assessment (Appendix C), which has these columns:

| Column | What goes in it |
|---|---|
| Test ID | A unique ID, such as T01, T02. Link it to a requirement: T03 tests requirement R3. |
| Test Case Description | What you're checking, in one plain sentence |
| Pre Steps | Anything to do before the test, e.g. "Delete expenses.txt" |
| Test Steps | The exact actions, numbered, e.g. "Select option 1, enter 'Taxi', 'Travel', '50'" |
| Preconditions | The state the system must be in, e.g. "Program running, no expenses recorded" |
| Test Data | The exact values you'll enter |
| Expected Result | What should happen, worked out **before** you run the test |
| Test date | When you ran it |
| Actual result | What really happened (or "as expected") |
| Status | Pass / Fail |
| comments | Bugs found, fixes made, observations |

**From requirement to test case**

Work through your requirements list one line at a time. Every functional requirement needs **at least one** test case. Most deserve two or three (normal, boundary, invalid).

1. Read the requirement and underline the testable words ("**not case-sensitive**", "**including GST**", "**when the program starts**").
2. Decide the test data, choosing values that make the expected result easy to calculate.
3. Write the expected result **first**. If you can't say what should happen, the requirement isn't clear enough. Go and ask (this is C02 in action).
4. Run the test later and record what actually happened, honestly.

**Sample completed test plan: Team Expense Tracker**

| Test ID | Test Case Description | Pre Steps | Test Steps | Preconditions | Test Data | Expected Result | Test date | Actual result | Status | comments |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 (R1) | Add a valid expense | Delete expenses.txt | 1. Run program 2. Select 1 3. Enter data | No expenses recorded | Taxi to airport / Travel / 62.40 | Confirmation shown; expense appears in list | 01/12/2026 | As expected | Pass | |
| T02 (R1) | Reject non-numeric amount | None | 1. Select 1 2. Enter data | Program running | Lunch / Catering / abc | Error message; asked to re-enter amount; program does not crash | 01/12/2026 | Program crashed with ValueError | Fail | Added try/except around float(); retested 02/12 Pass |
| T03 (R2) | List expenses in entry order | T01 complete | 1. Add Team lunch / Catering / 120 2. Select 2 | One expense recorded | As per steps | Taxi to airport listed first, Team lunch second | 01/12/2026 | As expected | Pass | |
| T04 (R3) | Category totals are correct | T03 complete | 1. Add Taxi home / Travel / 37.60 2. Select 3 | Two expenses recorded | As per steps | Travel: 100.00, Catering: 120.00 | 01/12/2026 | As expected | Pass | |
| T05 (R4) | Grand total incl. GST uses formula total × 1.1 | T04 complete | Select 4 | Expenses total 220.00 ex-GST | 220.00 | 242.00 (Excel formula `=G2*1.1`) | 01/12/2026 | 242.00 | Pass | Mathematical formula test case |
| T06 (R4) | Total with no expenses | Delete expenses.txt | 1. Run program 2. Select 4 | No expenses recorded | None | 0.00 shown, no error | 01/12/2026 | As expected | Pass | Boundary case |
| T07 (R5) | Search ignores case | T04 complete | 1. Select 5 2. Enter term | Three expenses recorded | TAXI | Both taxi expenses shown | 01/12/2026 | As expected | Pass | |
| T08 (R5) | Search with no match | T04 complete | 1. Select 5 2. Enter term | Three expenses recorded | parking | "No matching expenses" message | 01/12/2026 | As expected | Pass | |
| T09 (R6) | Expenses survive a restart | T04 complete | 1. Close program with Ctrl+C 2. Run program again 3. Select 2 | expenses.txt has 3 lines | None | All three expenses listed after restart | 01/12/2026 | As expected | Pass | Simulates a crash |
| T10 (R7) | Close period archives and resets | T09 complete | 1. Select 7 2. Confirm 3. Select 2 | Three expenses recorded | y | Archive file created; list now empty | 01/12/2026 | As expected | Pass | |
| T11 (R8) | Exit from menu | None | Select 8 | Program running | 8 | Goodbye message; program ends | 01/12/2026 | As expected | Pass | |

**Building the test plan in Excel**

The assessment asks you to use the **features** of a digital tool, not just type text. In Excel:

1. Type the column headings in row 1, then select the data and choose **Insert → Table** (or Ctrl+T). You get filtering, banded rows and a header row that stays tidy.
2. Turn on **Wrap Text** and set sensible column widths so long steps are readable.
3. Use **Data → Data Validation → List** on the Status column with the values `Pass,Fail,Not run`. Now nobody can type "passed!!".
4. Add **Conditional Formatting** on Status: green fill for Pass, red for Fail.
5. Use a **formula** for the expected result of the GST test case. If your ex-GST test total is in cell G6, the Expected Result cell can be `=G6*1.1`, or `=ROUND(G6*1.1,2)` to show cents. If the test data changes, the expected result updates itself. This is your **mathematical formula test case** for C18.
6. Optional: a summary cell like `=COUNTIF(Table1[Status],"Pass")&" of "&COUNTA(Table1[Status])&" passed"`.

In Word, use **Insert → Table**, apply a table style, repeat the header row across pages (**Layout → Repeat Header Rows**) and set landscape orientation, since there are 11 columns. Word can do simple formulas (**Layout → Formula**), but Excel is easier for a formula test case.

> **Assessment link:** C18 requires at least one test case that uses a mathematical formula, plus the template structure and technical language. Save the file in your Git repo (for example `docs/test_plan.xlsx`) so it is submitted with your code.

**Executing the plan**

1. Run each test exactly as written. Don't improvise; if the steps are wrong, fix the steps.
2. Record the **date**, the **actual result** and the **status** straight away.
3. If a test fails, don't delete it. Record the failure, debug (this is where your breakpoint screenshot for C20 comes from), fix, then **re-run** the test and record the retest in the comments. A plan with one honest fail-then-pass is better evidence than a suspiciously perfect one.
4. After any fix, re-run your other tests as well (regression).

> **Try it:** Pick two requirements from your own Expense Tracker and write three test cases for each in Excel using the Appendix C columns. Make one of them a formula test case.

### Lesson 6.4 Reviewing, debugging and documenting to an organisational procedure

Workplaces have procedures for how code is reviewed and signed off. In AT1 you'll be given one (Appendix E). It has four steps, and you'll be assessed on following them (C19). Here they are in plain English, applied to the Expense Tracker.

**1. Review the script**

- Re-read the requirements, then read your code beside them. Can you point to the lines that meet each requirement?
- Check coding standards: PEP 8 indentation, blank lines, whitespace, descriptive `snake_case` names, and the organisational rule of a one-line comment under each function declaration.
- Is it modular, with clear functions? Are names like `x` or `temp2` hiding meaning?
- Check the logic: what happens with an empty file, a blank search term, a negative amount?

**2. Debug the script**

- Run it in a controlled way, following your test plan.
- When something is wrong, use the tools: a breakpoint and the Variables panel in VS Code, `print()` statements, or the `pdb` debugger.
- Fix one thing at a time, then retest that test case and the ones around it.

**3. Document the script**

- Comments explain **why** and **what** for functions and tricky bits. They don't repeat the obvious.
- Write or update a `README.md` (see below).
- Keep the test plan up to date with results.

**4. Final testing and approval**

- Run the full test plan again, top to bottom.
- Present to the approver (your assessor) and ask for sign-off.

> **Tip:** Keep a short "review log" as you go, even a few lines in your logbook: "Review: renamed `t` to `total_ex_gst` (PEP 8 naming). Debug: T02 failed, added try/except. Docs: added README." This is exactly the evidence C19 is looking for.

**What goes in a README**

A README is the front page of your project. GitHub displays it automatically. Write it in Markdown (`README.md`):

```text
# Team Expense Tracker

A Python console app for logging team expenses and calculating totals incl. GST.

## Requirements
- Python 3.12 or later (no extra packages needed)

## How to run
    python expense_tracker.py

## How to use
1. Add expense - enter description, category and amount (ex-GST)
2. List expenses
...

## Example output
    Total incl. GST: $242.00

## Data file
Expenses are saved to expenses.txt as: date|description|category|amount

## Running the tests
    python -m unittest -v

## Documents
- docs/requirements.xlsx, docs/pseudocode.md, docs/test_plan.xlsx
```

### Lesson 6.5 The software development life cycle (SDLC)

The SDLC is the series of stages a piece of software goes through from idea to retirement. Names differ between organisations, but the stages are always recognisable:

| Stage | What happens | In your Expense Tracker / AT1 |
|---|---|---|
| 1. Requirements (analysis) | Find out what is needed. Read the brief, ask questions, write the requirements down | Requirements record (C01, C02) |
| 2. Design | Plan how it will work: algorithm, data structures, screens, decisions | Pseudocode, desk check, decision matrix (C03, C04, C08) |
| 3. Build (implementation) | Write the code to the design and the standards | The Python script (C05–C17) |
| 4. Test | Check it meets the requirements, then fix and retest | Test plan, unit tests, debugging (C18–C20) |
| 5. Deploy (release) | Put it in the hands of users | Present, get feedback, sign-off, push to GitHub (C21–C23) |
| 6. Maintain | Fix bugs, add features, keep it running | Updating based on feedback (C22) |

**Waterfall vs agile**

- **Waterfall:** do each stage once, in order, finishing one before starting the next. Predictable and well documented, but slow to react if requirements change. Common for fixed-scope, regulated projects.
- **Agile:** go through all the stages in short cycles (sprints, often 1–2 weeks), delivering a small working piece each time and getting feedback early. Copes well with change, but needs an engaged client and discipline.

The Expense Tracker was built in a fairly agile way: a small working version every week, extended and tested as you went. AT1 is closer to a mini-waterfall in a single session, with a feedback loop at the end.

> **At work:** Even non-software projects follow this shape: work out what's needed, plan, do, check, hand over, support. If you can explain the SDLC using a project from your own workplace, you understand it.

### Lesson 6.6 Presenting your work and acting on feedback

In AT1 you'll show your app to the assessor, receive feedback on at least one improvement (C21), make the change and show it again for sign-off (C22). This mirrors a real stakeholder demo.

**Presenting well**

- Start with the **requirement**, not the code: "The brief asked for X. Here's X working."
- Demo the happy path first, then show how it handles bad input.
- Have your test plan open, so you can say "all 11 tests pass, and here's the one that failed and how I fixed it".
- Show your code briefly: structure, comments, one or two standards you applied.
- Finish with a question: "What's one thing you'd improve?"

**Receiving feedback professionally**

- Listen fully, don't defend. Write the feedback down word for word.
- Ask clarifying questions: "When you say the output is hard to read, is it the number formatting or the layout?"
- Confirm what you'll change: "So I'll format totals to two decimal places with a dollar sign. Is that right?"

**Acting on feedback**

1. Make the change in a small, focused way.
2. Re-run the affected tests, plus the rest (regression).
3. Update the test plan, README or comments if they're affected.
4. Commit with a clear message, e.g. `Format totals as currency (assessor feedback)`.
5. Show the updated feature and ask for sign-off.

> **Try it:** Pair up in the forum or a breakout room. Spend three minutes each demonstrating your Expense Tracker, then give each other one specific, actionable improvement. Implement the improvement you received and post a before/after screenshot.

### Lesson 6.7 Saving and submitting with Git and GitHub

AT1 is submitted as a GitHub repo, with a final commit message of exactly `ASSESSMENT COMPLETE`, plus the repo link and a signed cover sheet in the LMS (C23). Practise the routine now so it's automatic on the day.

```text
git status
git add .
git commit -m "Add unit tests and test plan"
git push
```

| Command | What it does |
|---|---|
| `git status` | Shows which files are new, changed or staged. Run it first and last. |
| `git add .` | Stages all changes in the current folder for the next commit (or `git add test_plan.xlsx` for one file) |
| `git commit -m "message"` | Saves a snapshot of the staged changes with a message |
| `git push` | Uploads your commits to GitHub |
| `git log --oneline` | Lists recent commits so you can check yours is there |

**Good commit messages** are short, start with a verb and say what changed: `Add GST total function`, `Fix crash on non-numeric amount`, `Update README with test instructions`. Avoid `stuff`, `final`, `final2`.

**Check before you submit:**

1. Open your repo on github.com in a browser. Can you see the latest commit message and time?
2. Are all the documents there: requirements, pseudocode, desk check, decision matrix, test plan, breakpoint screenshot, README, code?
3. Is the repo **public** (as the AT1 instructions require), so your assessor can open it?
4. Copy the repo URL from the browser address bar and paste it into the LMS submission.

> **Watch out:** A common last-minute failure is committing but not pushing. Your work is only on GitHub after `git push` succeeds. Always check on github.com.

## Project build: Team Expense Tracker – step 6

This week you finish the project the professional way: tested, reviewed, documented and submitted. Allow 45 minutes, and more if your Week 5 version has bugs.

**1. Separate calculations from input/output (10 min)**

Create `expense_calcs.py` in your project and move (or copy) your pure calculation functions into it: `calculate_gst`, `total_incl_gst`, `category_totals`, `search_expenses` and `parse_expense_line`. Use the version in Lesson 6.2 as your target. In `expense_tracker.py`, replace the old code with an import:

```python
from expense_calcs import (
    GST_RATE,
    category_totals,
    parse_expense_line,
    search_expenses,
    total_incl_gst,
)
```

Run the app and check that options 3, 4 and 5 still work, and that `load_expenses()` still reads `expenses.txt` (it can now call `parse_expense_line()` for each line and skip any that return `None`).

**2. Write unit tests (10 min)**

Create `test_expense_calcs.py` with at least eight tests across your functions, including:

- one `assertAlmostEqual` money test for the GST total
- one `assertRaises` test
- one `setUp()` method with sample expenses
- one edge case (an empty list or a blank search term)

Run `python -m unittest -v` until everything passes.

**3. Write and run your test plan (15 min)**

In Excel, create `docs/test_plan.xlsx` using the Appendix C columns. Write at least one test case per requirement (R1–R8), with an Excel formula in the Expected Result for the GST total. Execute the plan, record actual results, dates and status. If something fails, debug it with a breakpoint, take a screenshot of the Variables panel, save it as `docs/breakpoint_screenshot.png`, fix the bug and record the retest.

**4. Review and document (5 min)**

Walk through the four-step organisational procedure in Lesson 6.4. Check that every function has a one-line comment under its declaration, that names are descriptive, and that indentation is 4 spaces. Write your `README.md`.

**5. Feedback and submit (5 min)**

Get one piece of feedback (peer, forum or teacher), implement it, then commit and push:

```text
git add .
git commit -m "Add unit tests, test plan and README"
git push
```

Check the repo on GitHub. Your finished project folder should look like this:

```text
expense-tracker/
    README.md
    expense_tracker.py
    expense_calcs.py
    test_expense_calcs.py
    expenses.txt
    docs/
        requirements.xlsx
        pseudocode.md
        desk_check.xlsx
        decision_matrix.xlsx
        test_plan.xlsx
        breakpoint_screenshot.png
```

### AT1 readiness checklist

Use this to check you can produce every piece of evidence on the day. Tick each one off after your dry run.

| Criterion | What you'll need to show | Practised in |
|---|---|---|
| C01 | A requirements record filled in from the brief and sample output | Weeks 1 and 6 |
| C02 | You asked the assessor clarifying questions about the requirements | Week 1 |
| C03 | Pseudocode with sequence, selection and iteration | Weeks 1–3 |
| C04 | A desk check record, with any logic errors found and fixed | Weeks 1, 3 |
| C05 | A working script that follows your pseudocode | Weeks 2–5 |
| C06 | You used an IDE and can explain why you chose it (purpose, needs, limits) | Week 1 |
| C07 | Two standards from the style guide, with two places each in your code where you applied them | Week 2 |
| C08 | A formal decision matrix for a syntax choice (e.g. indentation) | Week 2 |
| C09 | Consistent, meaningful comments, including one under each function declaration | Weeks 2, 4 |
| C10 | Data types, operators and expressions | Week 2 |
| C11 | Correctly scoped variables (local vs global) | Week 4 |
| C12 | At least one library function (e.g. from `random`) | Week 2 |
| C13 | Sequence, selection and iteration, with logical operators in conditions | Weeks 2–3 |
| C14 | At least two data structures | Week 4 |
| C15 | Reading from and writing to a text file | Week 5 |
| C16 | String manipulation | Week 4 |
| C17 | Meets the brief, with at least one requirement using a mathematical formula | Week 6 |
| C18 | A test plan in Word/Excel using table features, with a formula test case | Week 6 |
| C19 | Review, test, debug and document following the organisational procedure | Week 6 |
| C20 | A screenshot of variable values at a breakpoint in your IDE | Weeks 3, 6 |
| C21 | Presented to the assessor and received at least one improvement | Week 6 |
| C22 | Updated the app and re-presented it for sign-off | Week 6 |
| C23 | Final commit `ASSESSMENT COMPLETE` pushed, link and cover sheet submitted | Week 6 |

### Timed dry run (strongly recommended)

Before the assessment, do a full practice run under time pressure using a **different** brief. Set a timer for the same length as your assessment session and work through Parts A–D: requirements, pseudocode, desk check, decision matrix, script, test plan, debugging screenshot, feedback, commit.

**Practice brief: Timesheet Hours Calculator**

A small consultancy wants a console tool for staff to log their hours each day. The program should:

- record a day's entry: date, start hour, end hour (24-hour clock) and break minutes
- calculate hours worked for each entry (end − start − break ÷ 60) and reject an end time before the start time
- list all entries in the order entered, and show total hours for the week
- show total pay for the week at an hourly rate the user enters (hours × rate)
- save each entry to a text file as it is added and reload entries on start-up
- let the user clear the week's entries from a menu option, and exit from the menu

No solution is provided. Bring your attempt, or your questions, to the drop-in session.

### AT2 study guide

AT2 is open book. Your logbook and these guides are your best references. Each question area was taught here:

| Questions | Topic | Taught in |
|---|---|---|
| Q01–Q06 | Development platforms, scripting language characteristics, IDE choice, protocols, object model | Week 1 |
| Q07–Q11 | Data types, operators, variables, expressions, syntax rules | Week 2 |
| Q16–Q18 | Organisational coding standards, comments, single-line and block comments | Week 2 |
| Q12 | Sequence, selection and iteration | Week 3 |
| Q19–Q20 | Why debug; debugging techniques | Week 3 |
| Q13 | Data structures | Week 4 |
| Q15 | Organisational and legislative requirements | Week 5 |
| Q14 | Stages of developing a small application (SDLC) | Week 6, Lesson 6.5 |
| Q21 | The process you used to test your application | Week 6, Lessons 6.2–6.3 |

> **Tip:** Answer in your own words, and use your own Expense Tracker and AT1 work as examples. Q03, Q04 and Q21 ask specifically about what **you** did, so answer them after AT1 while it's fresh.

## Practice with generative AI

Attempt each task yourself first, then use AI to check or extend your work. Never paste AI output into an assessment.

1. **Practise extracting requirements:** "Give me a simple business narrative of not more than 500 words about the start of a small software development project. Write it so I can practise extracting functional requirements. Do not tell me the requirements." Write your list, then: "Check the following requirements I have identified and tell me if I have missed any major functional requirements or made mistakes: [paste your list]."
2. **Get an app to test:** "Give me a Python script that fulfils the following requirements: [paste your list]." Copy it into VS Code, write a test plan for it (with at least one formula test case), then run your plan. AI-written code often has bugs, so you'll probably find some.
3. **Unit test practice:** "Give me a small Python function with one subtle bug and no tests. Don't tell me where the bug is." Write `unittest` tests until one fails and reveals the bug.
4. **Presentation prep:** "What are the most important practices when presenting a software application to stakeholders for feedback, and when updating a script based on that feedback?" Compare the answer with Lesson 6.6.

## Knowledge check

1. Which type of testing checks a single function in isolation? (a) System testing (b) User acceptance testing (c) Unit testing (d) Integration testing
2. You fix a bug in the search feature, then re-run all your existing tests to make sure nothing else broke. What is this called?
3. Why should you use `assertAlmostEqual(result, 242.00, places=2)` rather than `assertEqual` when testing a GST total?
4. What does the `setUp()` method in a `unittest.TestCase` class do, and when does it run?
5. Write the `unittest` code that checks `calculate_gst(-5)` raises a `ValueError`.
6. In a test plan, why should the Expected Result be written before the test is run?
7. List the six SDLC stages in order and name one document or output produced at each.
8. You ran `git commit -m "ASSESSMENT COMPLETE"`, but your assessor says the commit isn't on GitHub. What did you most likely forget, and how do you check?

## Logbook and reflection

Add a final entry to your logbook covering:

- **Q21 notes:** describe, in your own words, the steps you took to test the Expense Tracker: unit tests, test plan, debugging, retesting. This is a rehearsal for your AT2 answer about AT1.
- **Q14 notes:** the SDLC stages in your own words, with one example from your project and one from your workplace.
- **Feedback:** what feedback did you receive this week, what did you change, and how did you confirm the change worked?
- **Readiness:** look at the AT1 checklist. Which three criteria are you least confident about? What will you do about each before the assessment?

## Resources

- [Software testing types (YouTube)](https://youtu.be/YaXJeUkBe4Y?si=hRuz61g39apUFxaX)
- [Python unit testing tutorial (YouTube)](https://youtu.be/6tNS--WetLI?si=hDTvnnS5WxvF-xP8)
- [Software development life cycle (YouTube)](https://youtu.be/Fi3_BjVzpqk?si=DO5zIHbt-qnIAnq9)
- [Python documentation: unittest](https://docs.python.org/3/library/unittest.html)
- [VS Code: Python testing](https://code.visualstudio.com/docs/python/testing)
- [GitHub Docs: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [GitHub Docs: Basic writing and formatting syntax (Markdown)](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Microsoft Support: Create and format tables in Excel](https://support.microsoft.com/en-us/office/create-and-format-tables-e81aa349-b006-4f8a-9806-5af9df0ac664)
- Code for this week: `code/week6/expense_calcs.py`, `code/week6/test_expense_calcs.py`, `code/week6/timesheet.py`, `code/week6/test_timesheet.py`

## Facilitator notes

**Knowledge check answers**

1. (c) Unit testing.
2. Regression testing.
3. Floats are stored in binary and calculations like `220 * 1.1` can produce `242.00000000000003`. `assertAlmostEqual` with `places=2` compares to the cent, which is what matters for money.
4. It creates fresh test data (fixtures) and runs before every individual test method, so tests can't affect each other.
5. `with self.assertRaises(ValueError):` on one line, then `calculate_gst(-5)` indented beneath it.
6. So the expected result comes from the requirement, not from whatever the code happened to do. Otherwise you're just confirming the bug.
7. Requirements (requirements record), design (pseudocode/desk check/decision matrix), build (script), test (test plan/results/unit tests), deploy (released app/GitHub push/sign-off), maintain (bug fixes, change log, updated versions). Accept reasonable equivalents.
8. `git push`. Check with `git status` ("Your branch is ahead of 'origin/main' by 1 commit") or by viewing the repo on github.com.

**Try it answers**

- Lesson 6.1 search inputs: normal "taxi" → matching taxi expenses; boundary "" or a single letter, or an empty expense list → no results / all containing that letter; invalid: a term with no match, e.g. "parking" → "no matching expenses" message. Also accept mixed case "TaXi" as the key case-insensitivity test.
- Lesson 6.2 break-on-purpose: with `GST_RATE = 0.01`, `test_gst_on_whole_number`, `test_gst_on_cents` and `test_total_incl_gst` fail; messages show e.g. `1.0 != 10.0`. Zero, category, search and parse tests still pass. Good discussion point: tests pinpoint which behaviour changed.
- Lesson 6.2 timesheet: sample solution in `code/week6/test_timesheet.py` (4 tests, verified passing). Extra edge cases to accept: same start and end, a break longer than the shift (the current function returns a negative number, which is a good "find the bug" discussion), non-integer hours.
- Lesson 6.3 and 6.6: check for correct columns, a formula in the expected result, and specific actionable feedback.

**Common misconceptions**

- Students write tests against functions that call `input()` and get stuck. Redirect them to separating calculations into pure functions first.
- Test files named `tests.py` or methods not starting with `test_` aren't discovered by `python -m unittest`. Check the naming convention.
- Running `python -m unittest` from the wrong folder gives "Ran 0 tests". Make sure the terminal is in the project folder.
- Expected results filled in **after** testing by copying the actual result. Stress this in the workshop.
- Confusing a test plan (requirements-level document) with unit tests (code). AT1 needs the test plan document; unit tests are good practice and good evidence for C19 but are not a substitute.
- Committing without pushing, or a private repo the assessor can't open.

**Timing tips**

- The two live demos are the core of the workshop. If time is short, cut the SDLC segment to two minutes and point to Lesson 6.5 and the video.
- Many students will arrive with unfinished Week 5 work. Make it clear that a test plan for a partly working app is still valid practice, since failed tests are legitimate results.
- Use the post-workshop drop-in to book individual 10-minute "mock presentations" (C21/C22 rehearsal), and remind everyone of the AT2 due date and the AT1 session date and logistics.
- Testing-heavy compliance items (C01 reading strategies, C19 procedure, presenting and submitting) are deliberately kept light. Cover them so they're mapped, but spend the time on unit tests and the test plan.
