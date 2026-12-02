# Week 5: Working with files and data

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Watch the short file read/write video and skim the file formats video. Check your Week 4 `expense_tracker.py` runs. |
| 2. Live workshop | 60 min | Live online (recorded) | Live demo: reading and writing text files, making the Expense Tracker crash resistant, parsing JSON. Quick tour of APIs, SQL and pandas. |
| 3. Learn & practise | 100 min | Self-paced | Lessons 5.1–5.4 (files and formats, about 60 min), Lesson 5.5 (legislation and policy, 15 min), Lessons 5.6–5.7 (APIs, SQL, ETL tour, 25 min) |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 5: load at startup, save on every add, close period, export to CSV and JSON |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, logbook entry (focus on Q15 notes), forum post |

**Optional extension (about 60 min, any time):** pandas and Jupyter notebooks.

Time is tight this week, so the priority is clear. **Reading and writing text files is the core skill.** It is a required criterion in your practical assessment. APIs, SQL, ETL and pandas are a guided tour. They show you where these skills lead in data work, but you won't be assessed on them.

## Learning outcomes

By the end of this week you will be able to:

- explain what sequential file access is and why programs save data to files
- open files in read (`r`), write (`w`) and append (`a`) mode using a `with` block
- read a text file line by line and turn each line into usable data with `strip()` and `split()`
- handle a missing file on first run without the program crashing
- add file handling steps to pseudocode and desk check them
- describe the TXT, CSV, JSON and XML formats and read each one with the Python standard library
- identify organisational and legislative requirements that apply when writing scripts, and what they mean in practice
- explain what an API, an SQL database and an ETL process are, and run a simple example of each
- (extension) load, filter and clean a dataset with pandas in a Jupyter notebook.

## Assessment links

| Code | What it means | Where you practise it this week |
|---|---|---|
| C15 | Use sequential access algorithms in your script to read from and write to text files | Lessons 5.1–5.3, Project build step 5 |
| C03, C04 | Pseudocode that includes file handling, checked with a desk check | Lesson 5.3 |
| C14, C16 | Data structures and string manipulation (used again when parsing lines) | Lessons 5.1, 5.4, Project build |
| C05, C17 | A script that meets its requirements (crash resistant saving is a typical requirement) | Project build step 5 |
| Q15 | Sources of organisational and legislative requirements for writing scripts | Lesson 5.5 |
| Q05 | Protocols a scripting language can use (HTTP/HTTPS in the API example) | Lesson 5.6 |

> **Assessment link:** The practical assessment brief asks for data that survives a crash and is reloaded when the program starts. That is exactly what you build in this week's project step, in a different scenario. If you can do it here without notes, you are ready.

## Prepare (before the live workshop)

Spend about 20 minutes on this:

1. Watch the file reading and writing walkthrough: [Python file read/write (YouTube)](https://youtu.be/Uh2ebFW8OYM?si=YNFb57oHM3WHZm0G).
2. Skim the file formats overview: [Data file formats explained (YouTube)](https://youtu.be/LkriaLlkByM?si=wTgdGJrBR2NJot01). You don't need to remember everything. Just notice what CSV, JSON and XML look like.
3. Open your Week 4 `expense_tracker.py` in VS Code and run it once. Make sure it works before we add to it. If it doesn't, post the error in the forum before the workshop.
4. Think of one file you deal with at work that is created or read by a system: an export, a report, a log. What format is it in?

## Live workshop plan (60 minutes)

| Time | Activity | Who |
|---|---|---|
| 0:00–0:05 | Welcome, check-in. Quick poll: "What file formats do you handle at work?" | Teacher and all |
| 0:05–0:20 | Live demo: write, append and read a text file. Show what `w` does to an existing file (the classic data-loss mistake). Handle a missing file on first run. | Teacher demo, students follow along |
| 0:20–0:35 | Guided coding: make the Expense Tracker load `expenses.txt` at startup and append on every add. Kill the program mid-run to prove the data survives. | Students code, teacher circulates in breakout rooms or on screen-share |
| 0:35–0:45 | Live demo: read and parse a JSON file into a list of dictionaries, then write it back out | Teacher demo |
| 0:45–0:55 | Tour (no need to code along): calling a public API, a 10-line SQLite query, what ETL means, a glimpse of pandas in Jupyter | Teacher demo |
| 0:55–1:00 | Legislation quick discussion: "What law or policy at your workplace affects how data is stored?" Wrap-up and next steps. | All |

## Lessons

### Lesson 5.1 Why files, and what "sequential access" means

Everything your programs have stored so far lives in **memory** (RAM). Memory is fast, but it is wiped the moment the program ends, crashes or the laptop restarts. If the Expense Tracker forgets every expense when you close it, it's not much use.

A **file** on disk is **persistent storage**: the data stays after the program stops. Saving data so it outlives the program is called **data persistence**.

**Sequential access** means reading or writing a file in order, from the start to the end, one piece at a time. It's like a cassette tape or reading a book page by page. You can't jump straight to line 500. You read lines 1 to 499 on the way. Text files are almost always handled sequentially, and for small files (thousands of lines) it's fast and simple.

The other approach, **random (direct) access**, jumps straight to a position. Databases do this behind the scenes. You don't need it for this course.

The basic pattern for any file work in Python:

1. **Open** the file and say what you want to do (the mode).
2. **Read or write** the data, in order.
3. **Close** the file so the changes are saved and the file is released.

Python's `with` block does step 3 for you automatically, even if an error happens part way through. Always use it.

| Mode | Meaning | If the file exists | If the file doesn't exist |
|---|---|---|---|
| `"r"` | Read | Reads from the start | Error: `FileNotFoundError` |
| `"w"` | Write | **Wipes it** and starts empty | Creates it |
| `"a"` | Append | Adds to the end, keeps existing data | Creates it |

> **Watch out:** `"w"` silently erases everything already in the file. If you mean "add another line", you want `"a"`. This is the most common file bug beginners make, and it causes real data loss.

Here is a complete example. It writes a small timesheet, appends a day, then reads it back line by line and adds up the hours (file `code/week5/01_write_read_append.py`):

```python
FILENAME = "timesheet.txt"

# 1. Write ("w") creates the file, or wipes it if it already exists
with open(FILENAME, "w", encoding="utf-8") as file:
    file.write("Mon|7.5\n")
    file.write("Tue|8.0\n")

# 2. Append ("a") adds to the end without touching what is already there
with open(FILENAME, "a", encoding="utf-8") as file:
    file.write("Wed|6.5\n")

# 3. Read ("r") one line at a time, from the top to the bottom
total_hours = 0.0
with open(FILENAME, "r", encoding="utf-8") as file:
    for line in file:
        day, hours = line.strip().split("|")
        total_hours += float(hours)
        print(f"{day}: {hours} hours")

print(f"Total: {total_hours} hours")
```

Output:

```text
Mon: 7.5 hours
Tue: 8.0 hours
Wed: 6.5 hours
Total: 22.0 hours
```

Look closely at the reading loop. This is the heart of this week:

- `for line in file:` reads **one line at a time**, in order. That's sequential access.
- Every line ends with an invisible newline character `\n`. `line.strip()` removes it, plus any stray spaces.
- `.split("|")` breaks the line into a list at each `|`, so `"Mon|7.5"` becomes `["Mon", "7.5"]`.
- Everything read from a text file is a **string**. `float(hours)` converts it to a number so you can add it up.
- When writing, you must add the `\n` yourself, or every record ends up on one long line.

**Why `encoding="utf-8"`?** It tells Python exactly how to turn characters into bytes. Without it, Windows and macOS can use different defaults, and names like "Zoë" or "Nguyễn" can be garbled when a file moves between computers. Always include it.

**Why the `|` separator?** We need a character that separates fields and is unlikely to appear inside the data. A comma is a poor choice for free text ("Lunch, coffee and cake" would split into three fields). A pipe `|` is rarely typed by users.

> **Try it:** Write a script that creates `todo.txt` with three tasks (one per line), then appends a fourth task, then reads the file and prints the tasks numbered 1 to 4. Run it twice. Does the list grow to 8 on the second run? Why or why not?

> **At work:** Log files, system exports and many "drop folder" integrations are plain text files processed sequentially, line by line. The loop you just wrote is the same one used to process a 50,000-line server log.

### Lesson 5.2 The first-run problem and other file errors

Reading a file that doesn't exist raises `FileNotFoundError` and crashes the program. That's exactly what happens the very first time someone runs a program that loads saved data: there's nothing saved yet.

There are two common fixes. Both are fine. Pick one and use it consistently.

**Option 1: check first, using the `os` library**

```python
import os


def load_lines(filename):
    """Return a list of non-blank lines from a file, or [] if it's missing."""
    if not os.path.exists(filename):
        print(f"{filename} not found - starting with an empty list")
        return []
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip() != ""]
```

**Option 2: try it and handle the error (you learned `try`/`except` in Week 3)**

```python
def load_lines_try(filename):
    """Same job using try/except instead of checking first."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip() != ""]
    except FileNotFoundError:
        print(f"{filename} not found - starting with an empty list")
        return []
```

Both are in `code/week5/02_first_run_safe.py`. Notice both also skip **blank lines**. A blank line at the end of a file is very common, and `"".split("|")` would give you a list with one empty item, which breaks the next step.

Other things that go wrong with files, and what to do:

| Problem | Example | Defence |
|---|---|---|
| File missing | First run | `os.path.exists()` or `except FileNotFoundError` |
| Malformed line | Someone edited the file by hand and broke a line | Check `len(parts)` after splitting; skip and report the line |
| Bad number | `"abc"` where an amount should be | `try: float(...)` / `except ValueError` |
| Wrong folder | File saved where you didn't expect | Run the program from the project folder; print `os.getcwd()` to see where Python is looking |
| No permission | File open in Excel, or a read-only network drive | `except PermissionError`, tell the user to close the file |

> **Watch out:** Python looks for files relative to the **current working directory**, which is the folder the program was run from. That isn't always the folder the `.py` file is in. In VS Code, open your project **folder** (File > Open Folder) rather than a single file, and run from the integrated terminal, so the two match.

### Lesson 5.3 File handling in pseudocode, with a desk check

File steps belong in your algorithm just like any other step. Use plain, consistent words: OPEN, READ, WRITE, APPEND, CLOSE, and "FOR EACH line IN file".

Here is the pseudocode for loading saved expenses when the program starts:

```text
FUNCTION load_expenses(filename)
    SET expenses TO empty list
    IF filename does not exist THEN
        RETURN expenses
    END IF
    OPEN filename FOR READING
    SET line_number TO 0
    FOR EACH line IN file
        SET line_number TO line_number + 1
        SET line TO line with spaces and newline removed
        IF line is empty THEN
            SKIP to next line
        END IF
        SPLIT line at "|" INTO parts
        IF number of parts is not 4 THEN
            DISPLAY "Skipped line " + line_number
            SKIP to next line
        END IF
        ADD {date: parts[0], description: parts[1], category: parts[2], amount: parts[3] as number} TO expenses
    END FOR
    CLOSE file
    RETURN expenses
END FUNCTION
```

Now **desk check** it. Pretend you are the computer and trace the variables by hand. Use this test file, which deliberately includes a blank line and a broken line:

```text
2026-11-02|Taxi to client|Travel|38.50

Team lunch|120
2026-11-03|Printer paper|Stationery|24.95
```

| Step | line_number | line (after strip) | parts count | Action | expenses (count) |
|---|---|---|---|---|---|
| Start | 0 | – | – | file exists, open it | 0 |
| Line 1 | 1 | Taxi to client line (Travel, 38.50) | 4 | add | 1 |
| Line 2 | 2 | (empty) | – | skip | 1 |
| Line 3 | 3 | Team lunch line (only 2 fields) | 2 | display "Skipped line 3", skip | 1 |
| Line 4 | 4 | Printer paper line (Stationery, 24.95) | 4 | add | 2 |
| End | 4 | – | – | close, return | 2 |

The desk check confirms the algorithm loads two good expenses, ignores the blank line and reports line 3. It also shows the algorithm **doesn't** handle an amount like `abc`: "parts[3] as number" would fail. That's a logic gap you've found before writing a single line of Python. Fix it in the pseudocode by adding a check that the amount is a valid number. This is exactly the kind of evaluation the assessment expects in a desk check.

> **Try it:** Write pseudocode for **saving** one new expense (open in append mode, join the four fields with `|`, write the line plus a newline, close). Desk check it by writing out exactly what the file contains after adding two expenses, starting from an empty file.

### Lesson 5.4 Common data file formats: TXT, CSV, JSON and XML

In data work you will meet the same handful of formats over and over. Here is the same staff data in each:

**TXT (plain text, your own layout)**

```text
Priya|Finance|37.5
Sam|IT|40.0
```

**CSV (comma-separated values)**

```text
name,team,hours
Priya,Finance,37.5
Sam,IT,40.0
```

**JSON (JavaScript Object Notation)**

```text
[
  {"name": "Priya", "team": "Finance", "hours": 37.5},
  {"name": "Sam", "team": "IT", "hours": 40.0}
]
```

**XML (eXtensible Markup Language)**

```text
<staff>
  <person team="Finance"><name>Priya</name><hours>37.5</hours></person>
  <person team="IT"><name>Sam</name><hours>40.0</hours></person>
</staff>
```

| Format | Strengths | Weaknesses | Where you'll see it |
|---|---|---|---|
| TXT | Simplest possible; human readable; easy to append one line at a time | No standard structure, so you invent and document your own; everything is a string | Logs, simple app data, config notes |
| CSV | Opens in Excel; compact; universal for tables | Flat rows only; commas or quotes in data need care; no data types | Spreadsheet exports, finance and HR system extracts, data analysis |
| JSON | Keeps structure (lists inside dictionaries); keeps numbers and true/false; maps directly to Python lists and dicts | Must rewrite the whole file to change it; harder to edit in Excel | Web APIs, app settings, NoSQL databases |
| XML | Very strict and self-describing; supports validation (schemas) and attributes | Verbose; more code to parse | Government and banking data exchange, older enterprise systems, Office files (`.docx` is zipped XML) |

Python reads all four with **built-in libraries**, so there's nothing to install. This is `code/week5/03_file_formats.py`, shortened:

```python
import csv
import json
import xml.etree.ElementTree as ET

staff = [
    {"name": "Priya", "team": "Finance", "hours": 37.5},
    {"name": "Sam", "team": "IT", "hours": 40.0},
]

# CSV - newline="" stops blank lines appearing on Windows
with open("staff.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "team", "hours"])
    writer.writeheader()
    writer.writerows(staff)

with open("staff.csv", "r", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print("CSV :", row["name"], float(row["hours"]))  # values are strings

# JSON - dump writes, load reads
with open("staff.json", "w", encoding="utf-8") as file:
    json.dump(staff, file, indent=2)

with open("staff.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)  # a list of dictionaries again
for person in loaded:
    print("JSON:", person["name"], person["hours"])  # numbers stay numbers

# XML - find elements, read text and attributes
xml_text = """<staff>
  <person team="Finance"><name>Priya</name><hours>37.5</hours></person>
  <person team="IT"><name>Sam</name><hours>40.0</hours></person>
</staff>"""
root = ET.fromstring(xml_text)  # use ET.parse("file.xml").getroot() for a file
for person in root.findall("person"):
    print("XML :", person.find("name").text, person.get("team"))
```

Key ideas:

- **Parsing** means turning text from a file into data structures your program can use: lists, dictionaries and numbers.
- `csv.DictReader` gives you each row as a dictionary keyed by the header row. It handles commas inside quoted values properly, which a simple `split(",")` doesn't.
- `json.load` turns a whole JSON file into Python lists and dictionaries in one line. `json.dump` does the reverse.
- With XML you walk the tree: `findall` finds child elements, `.text` gets the text inside a tag, and `.get()` reads an attribute.

> **Try it:** Take the `timesheet.txt` file from Lesson 5.1 and convert it to `timesheet.json` as a list of dictionaries like `{"day": "Mon", "hours": 7.5}`. Then open the JSON file in VS Code and look at it. (Solution: `code/week5/tryit_5_4_txt_to_json.py`.)

> **At work:** Next time you click "Export" in a business system, check the options. Choosing CSV for a spreadsheet user and JSON for a developer is a small decision that saves people time.

### Lesson 5.5 Organisational and legislative requirements for writing scripts

Scripts don't exist in a vacuum. The moment a script touches real data, especially data about people, laws and workplace policies apply. You don't need to be a lawyer, but you do need to know which rules exist and what they mean for your code.

**Legislative requirements (Australia)**

| Source | What it covers | What it means for your scripts |
|---|---|---|
| Privacy Act 1988 (Cth) and the 13 Australian Privacy Principles (APPs) | How organisations collect, use, store, disclose and secure personal information | Only collect what you need. Keep files with personal data secure. Don't copy customer data into test files or emails. |
| Notifiable Data Breaches (NDB) scheme (part of the Privacy Act) | Eligible data breaches likely to cause serious harm must be reported to the OAIC and affected people | A CSV of client details left on a shared drive or public GitHub repo can be a notifiable breach |
| State and territory privacy laws (for example, the Privacy and Data Protection Act 2014 in Victoria; Health Records Act 2001 in Victoria) | Personal and health information held by state public sector organisations | Public sector and health roles often have extra rules about where data can be stored |
| Copyright Act 1968 (Cth) | Ownership of creative works, which includes source code | Code you write at work usually belongs to your employer. Code you copy from the internet has an owner. |
| Open-source licences (MIT, Apache 2.0, GPL) | Conditions for reusing other people's code and libraries | Check the licence before using a library or snippet in work code. Some (GPL) require you to share your code too. |
| Spam Act 2003 (Cth), regulated by ACMA | Commercial electronic messages need consent, identification and an unsubscribe option | A script that bulk-emails or texts customers must respect consent and unsubscribe lists |
| Work Health and Safety Act 2011 (and state equivalents) | Safe work, including ergonomics for desk work | Set up your workstation, take breaks from long coding sessions |

**Organisational requirements**

These come from your employer rather than the law, but you're still expected to follow them:

- **Coding standards and style guides**, such as PEP 8 plus house rules (like the commenting rule in the assessment's style guide)
- **Information security policy**: never hardcode passwords or API keys in scripts, don't commit secrets to Git, and use approved storage
- **Data classification and retention**: how long data is kept, where it may be stored, and when it must be deleted or archived
- **Change control**: getting approval and testing before a script runs against live systems
- **Acceptable use of IT and AI tools**: for example, whether you may paste company data into a public AI chatbot (often the answer is no)
- **Documentation and version control procedures**: README files, commit messages, code review.

Here's what that looks like in practice:

```python
# Bad - password in the code, and it ends up on GitHub
DB_PASSWORD = "Winter2026!"

# Better - read it from the environment, set outside the code
import os
DB_PASSWORD = os.environ.get("DB_PASSWORD")
```

```python
# Bad - logs full personal details
print(f"Processing {customer['name']}, {customer['email']}, {customer['dob']}")

# Better - log only what is needed to trace the record
print(f"Processing customer ID {customer['id']}")
```

> **Try it:** Find one organisational policy at your own workplace (or a public one from a government department or a university) that would affect a script handling staff or customer data. Note its name, where it's published, and one rule it would impose on your code. Post it in the forum.

> **Assessment link:** Your logbook notes from this lesson (the names of two sources and what they cover) are what you need for Q15 in the short answer assessment. Write them in your own words.

### Lesson 5.6 A tour: APIs and SQL databases

This lesson is a **tour**. Run the examples, read the comments, and get a feel for what's possible. You won't be assessed on writing these yourself.

**APIs**

An **API** (Application Programming Interface) is a way for one program to ask another for data or to do something. A **REST API** on the web works like this:

1. Your script sends an **HTTP request** (usually `GET`) to a URL, called the **endpoint**.
2. The server sends back a **response** with a **status code** (200 means OK, 404 means not found, 401 means not authorised) and data, usually in **JSON**.
3. Your script parses the JSON into lists and dictionaries, exactly like reading a JSON file.

HTTP and HTTPS are **protocols**: agreed rules for how computers talk. Python can use many protocols through its libraries. HTTP/HTTPS (`urllib`, `requests`), FTP (`ftplib`), SMTP for email (`smtplib`), and others.

This example uses only the standard library and a free public currency API that needs no key. **It needs an internet connection.** (`code/week5/04_api_request.py`)

```python
import json
import urllib.request

URL = "https://api.frankfurter.app/latest?from=AUD&to=USD,NZD,EUR"

try:
    with urllib.request.urlopen(URL, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
except OSError as error:  # covers no internet, timeouts, HTTP errors
    print(f"Could not reach the API: {error}")
else:
    print(f"Rates on {data['date']} for 1 {data['base']}:")
    for currency, rate in data["rates"].items():
        print(f"  {currency}: {rate}")
```

Most professional code uses the third-party `requests` library (`pip install requests`), which is shorter to write. Most real APIs need an **API key**, which is a secret and must be handled like a password (see Lesson 5.5).

**SQL databases**

When data grows past a few thousand rows, or several people need it at once, it usually moves into a **database**. You talk to relational databases with **SQL** (Structured Query Language). Python includes **SQLite**, a small database that lives in a single file, so you can practise without any server. (`code/week5/05_sqlite_demo.py`)

```python
import sqlite3

connection = sqlite3.connect(":memory:")  # or "team.db" to keep a file
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE expense (
        id INTEGER PRIMARY KEY,
        description TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL
    )
""")

rows = [
    ("Taxi to client", "Travel", 38.50),
    ("Team lunch", "Catering", 120.00),
    ("Printer paper", "Stationery", 24.95),
    ("Airport parking", "Travel", 42.00),
]
# The ? placeholders keep data separate from the SQL (prevents SQL injection)
cursor.executemany(
    "INSERT INTO expense (description, category, amount) VALUES (?, ?, ?)", rows)
connection.commit()

cursor.execute(
    "SELECT category, SUM(amount) FROM expense GROUP BY category ORDER BY category")
for category, total in cursor.fetchall():
    print(f"{category:<12} ${total:>7.2f}")

connection.close()
```

The pattern is the same for any database: **connect, execute SQL, fetch results, close**. For Microsoft SQL Server at work you would use a library such as `pyodbc` or `pymssql` and a connection string from your database administrator. The connection string contains credentials, so keep it out of your code.

> **Watch out:** Never build SQL by gluing user input into the query string, like `"... WHERE name = '" + name + "'"`. That allows **SQL injection**, a serious security hole. Always use `?` placeholders as shown.

> **Try it:** In the SQLite example, add a query that lists only the Travel expenses, using a `?` placeholder for the category.

### Lesson 5.7 A tour: ETL, the data analyst's pipeline

**ETL** stands for **Extract, Transform, Load**. It's how raw data from many messy sources becomes clean data you can trust for reporting and analysis.

| Stage | What happens | Examples |
|---|---|---|
| Extract | Pull data out of its source systems | Read a CSV export, call an API, query a database |
| Transform | Clean, standardise, validate, combine and calculate | Trim spaces, fix capitalisation, convert text to numbers, reject or flag bad rows, add GST |
| Load | Put the clean data where it will be used | A database table, a data warehouse, a report-ready CSV, a dashboard |

Key principles:

- **Never trust raw data.** Expect blanks, typos, wrong types and duplicates.
- **Don't silently drop bad data. Log it**, including where it was found (file and line), so someone can fix the source.
- **Keep the raw data unchanged.** Transform a copy, so you can rerun the pipeline.
- **Make it repeatable.** A script that cleans data the same way every time beats manual fixes in Excel.

Here's a complete mini pipeline using only skills you already have (`code/week5/06_mini_etl.py`, shortened):

```python
import csv
import io
import sqlite3

# EXTRACT
raw_csv = """date,description,category,amount
2026-11-02,Taxi to client,travel,38.50
2026-11-03,Team lunch,CATERING,120
2026-11-03,Printer paper,Stationery,abc
2026-11-04,,Travel,15.00
2026-11-05, Airport parking ,Travel ,42
"""
rows = list(csv.DictReader(io.StringIO(raw_csv)))

# TRANSFORM - clean, standardise and log anything rejected
clean_rows = []
problems = []
for line_number, row in enumerate(rows, start=2):  # line 1 is the header
    description = row["description"].strip()
    category = row["category"].strip().title()
    try:
        amount = float(row["amount"])
    except ValueError:
        problems.append(f"line {line_number}: bad amount '{row['amount']}'")
        continue
    if description == "":
        problems.append(f"line {line_number}: missing description")
        continue
    clean_rows.append((row["date"], description, category, amount))

# LOAD
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE expense (date TEXT, description TEXT, category TEXT, amount REAL)")
db.executemany("INSERT INTO expense VALUES (?, ?, ?, ?)", clean_rows)
print(f"Loaded {len(clean_rows)} rows, rejected {len(problems)}:")
for problem in problems:
    print("  -", problem)
```

Output:

```text
Loaded 3 rows, rejected 2:
  - line 4: bad amount 'abc'
  - line 5: missing description
```

Notice that "travel", "CATERING" and "Travel " all became tidy categories. That's the string manipulation from Week 4 doing real data cleaning work.

> **At work:** If you've ever spent Monday morning fixing the same spreadsheet export by hand, that's a manual ETL process waiting to be automated.

### Extension (optional): pandas and Jupyter notebooks

**pandas** is the most widely used Python library for data analysis. It loads a whole table into a **DataFrame** (think: a spreadsheet inside Python) and lets you filter, clean and summarise it in a few lines. **Jupyter notebooks** let you run code in small cells and see the results (tables, charts) right underneath. They're ideal for exploring data.

Set up (in your activated virtual environment, in the VS Code terminal):

```text
pip install pandas notebook
```

VS Code can open `.ipynb` notebook files directly (install the Jupyter extension when prompted), or run `jupyter notebook` in the terminal to use the browser version.

Try this, one block per notebook cell (`code/week5/07_pandas_extension.py`):

```python
import io
import pandas as pd

raw_csv = """date,description,category,amount
2026-11-02,Taxi to client,travel,38.50
2026-11-03,Team lunch,CATERING,120
2026-11-03,Printer paper,Stationery,abc
2026-11-04,,Travel,15.00
2026-11-05,Airport parking,Travel ,42
"""
df = pd.read_csv(io.StringIO(raw_csv))  # normally: pd.read_csv("expenses.csv")
df.head()
```

```python
# Standardise text, convert amounts (bad values become NaN = missing)
df["category"] = df["category"].str.strip().str.title()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Record WHERE bad data was found before removing it
bad = df[df["amount"].isna() | df["description"].isna()]
bad.to_csv("bad_rows_log.csv")  # keep a record for follow-up
df = df.drop(bad.index)
bad
```

```python
# Filter and summarise
print(df[(df["category"] == "Travel") & (df["amount"] > 20)])
df.groupby("category")["amount"].sum()
```

Once you've finished the project build, point `pd.read_csv` at the `expenses.csv` your Expense Tracker exports, and summarise your own data.

## Project build: Team Expense Tracker – step 5

**Goal:** make the tracker **crash resistant**. Every expense is saved to `expenses.txt` the moment it is added, saved expenses are loaded when the program starts, the user can close the period, and data can be exported to CSV and JSON.

**Where you're starting from:** your Week 4 `expense_tracker.py`, with `show_menu`, `add_expense`, `list_expenses`, `category_totals`, `total_incl_gst`, `search_expenses` and `main`, storing expenses as a list of dictionaries with keys `date`, `description`, `category` and `amount`.

**File format:** one expense per line, fields separated by `|`, amount ex GST as a plain number:

```text
2026-11-30|Taxi to client|Travel|38.50
2026-11-30|Team lunch|Catering|120.00
```

**Step-by-step:**

1. **Update your pseudocode first.** Add `load_expenses` (from Lesson 5.3, including the amount check you added) and the save step from the Lesson 5.3 Try it. Desk check both with a small sample file. Commit the pseudocode to your repo.
2. **Add imports and constants** at the top: `import csv`, `import json`, `import os` (you already import `datetime`), plus `DATA_FILE = "expenses.txt"` and `SEPARATOR = "|"`.
3. **Write `load_expenses(filename)`.** Return an empty list if the file doesn't exist. Read line by line, `strip()`, skip blanks, `split(SEPARATOR)`, skip and report lines without exactly 4 fields or with a bad amount, and build a dictionary for each good line.
4. **Write `save_expense(filename, expense)`.** Open in **append** mode, join the four fields with `|`, format the amount with `:.2f`, and write the line plus `"\n"`.
5. **Protect the file format.** If a user types `|` in a description, it would add a fifth field and break the line. Replace it, for example `text.strip().replace("|", "/")`.
6. **Call `save_expense` inside `add_expense`**, straight after `expenses.append(expense)`. Saving immediately (not just on exit) is what makes it crash resistant.
7. **Call `load_expenses` at the start of `main()`** instead of starting with an empty list, and print how many expenses were loaded.
8. **Add menu option 6 "Close period".** If the data file exists, rename it to `expenses_archive_YYYY-MM-DD.txt` using `os.rename`, then empty the list in memory with `expenses.clear()`. The next run starts fresh, but the history is kept.
9. **Add menu option 7 "Export to CSV and JSON"** using `csv.DictWriter` and `json.dump` (Lesson 5.4).
10. **Move Exit to option 8** and update the menu text, the loop condition and the "invalid choice" message.

Here are the new functions from the target solution. The full program is in `code/week5/expense_tracker.py`. Try writing them yourself first.

```python
def load_expenses(filename):
    """Read saved expenses from the text file into a list of dictionaries."""
    expenses = []
    if not os.path.exists(filename):
        # First run, or the period was just closed: nothing to load yet
        return expenses

    with open(filename, "r", encoding="utf-8") as file:
        line_number = 0
        for line in file:
            line_number += 1
            line = line.strip()
            if line == "":
                continue
            parts = line.split(SEPARATOR)
            if len(parts) != 4:
                print(f"Skipped line {line_number}: expected 4 fields")
                continue
            try:
                amount = float(parts[3])
            except ValueError:
                print(f"Skipped line {line_number}: bad amount '{parts[3]}'")
                continue
            expenses.append({
                "date": parts[0],
                "description": parts[1],
                "category": parts[2],
                "amount": amount,
            })
    return expenses


def save_expense(filename, expense):
    """Append one expense to the end of the text file."""
    line = SEPARATOR.join([
        expense["date"],
        expense["description"],
        expense["category"],
        f"{expense['amount']:.2f}",
    ])
    with open(filename, "a", encoding="utf-8") as file:
        file.write(line + "\n")


def close_period(expenses):
    """Archive the data file with today's date and clear memory."""
    if os.path.exists(DATA_FILE):
        archive_name = f"expenses_archive_{datetime.date.today().isoformat()}.txt"
        if os.path.exists(archive_name):
            os.remove(archive_name)  # one archive per day; replace older copy
        os.rename(DATA_FILE, archive_name)
        print(f"Period closed. Archived to {archive_name}")
    else:
        print("Nothing to archive.")
    expenses.clear()


def export_expenses(expenses):
    """Export expenses to expenses.csv and expenses.json."""
    with open("expenses.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["date", "description", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)
    with open("expenses.json", "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)
    print(f"Exported {len(expenses)} expenses to expenses.csv and expenses.json")
```

And the start of `main()`:

```python
def main():
    """Load saved data then run the menu until the user exits."""
    expenses = load_expenses(DATA_FILE)
    print(f"Loaded {len(expenses)} saved expenses.")
```

**Test it like a user (and like a tester):**

| Test | Steps | Expected result |
|---|---|---|
| First run | Delete `expenses.txt`, run the program | "Loaded 0 saved expenses", no crash |
| Saves on add | Add two expenses, then open `expenses.txt` in VS Code (don't exit the program) | Both lines are already in the file |
| Crash resistance | Add an expense, then press Ctrl+C to kill the program. Run it again. | The expense is loaded |
| Bad data | Add a line `rubbish` to the file by hand, then run | "Skipped line N", other expenses load fine |
| Separator in input | Add an expense with description `Lunch | coffee` | Saved as `Lunch / coffee`, file still loads |
| Close period | Choose option 6, then list expenses, then exit and rerun | Archive file created, list is empty, rerun loads 0 |
| Export | Choose option 7, open both files | CSV opens in Excel; JSON shows a list of dictionaries |

> **Tip:** Add `expenses.txt`, `expenses_archive_*.txt`, `expenses.csv` and `expenses.json` to a `.gitignore` file in your repo. Data files usually don't belong in version control, especially if they could contain real or personal information (remember Lesson 5.5).

When it all works, commit with a meaningful message, for example `Add file persistence, close period and export`, and push to GitHub.

## Practice with generative AI

**The rule:** attempt it yourself first. Use AI for practice problems and feedback, not to write your answers. Never paste real workplace or personal data into a public AI tool.

1. **Practice problem (pseudocode with files):** "Give me a problem I can use to practise algorithmic problem solving in pseudocode. The problem must involve reading data from a text file and writing results to another text file. Don't give me the solution immediately, I'll ask for it after I've attempted my own."
2. **Feedback on your code:** "Here is my Python function that loads data from a text file. Review it for correctness, error handling for missing files and bad lines, and PEP 8 style. Don't rewrite it, just list the issues and why they matter: <paste your function>"
3. **Test data for pandas (extension):** "Give me a test dataset in CSV format (maximum 50 rows) of office expenses for learning pandas. Include some deliberately bad data: blanks, inconsistent capitalisation and non-numeric amounts."
4. **Legislation research:** "What Australian laws and typical organisational policies apply to a Python script that stores customer names and email addresses in a file? Give a one-sentence summary of each." Then check what it says against the official source (for example, oaic.gov.au). AI can be confidently wrong about laws.

## Knowledge check

1. Which file mode would you use to add a new line to the end of an existing log file without losing what's already there? A) `"r"` B) `"w"` C) `"a"` D) `"x"`
2. What does "sequential access" mean when reading a file?
3. A line read from a file is `"2026-11-02|Taxi|Travel|38.50\n"`. Write the Python needed to get the amount as a number you can add up.
4. Your program crashes with `FileNotFoundError` the first time a new user runs it. Describe two ways to fix this.
5. Why is it better to save each expense to the file as it's added, rather than saving everything when the user chooses Exit?
6. Which format would you choose to send nested data (an order that contains a list of items) from a web API? A) TXT B) CSV C) JSON D) None of these
7. Name two sources of legislative or organisational requirements that apply when writing a script that stores staff names and phone numbers, and give one practical implication of each.
8. What do the E, T and L in ETL stand for, and what should a good ETL process do with rows of bad data?

## Logbook and reflection

Spend about 10 minutes on your logbook:

1. Write the read loop pattern (open, for each line, strip, split, convert) from memory, then check it against Lesson 5.1. What did you forget?
2. In your own words, list **two sources of organisational or legislative requirements** for writing scripts and what each one means for your code. (This is your Q15 note for the short answer assessment.)
3. Which of the four file formats does your workplace use most, and why do you think that is?
4. What was the trickiest bug you hit in this week's project build, and how did you find it? (Debugging techniques are Q19 and Q20.)

Post one insight or question in the forum, and reply to one classmate's post.

## Resources

- [Python file read/write (YouTube)](https://youtu.be/Uh2ebFW8OYM?si=YNFb57oHM3WHZm0G)
- [Data file formats explained (YouTube)](https://youtu.be/LkriaLlkByM?si=wTgdGJrBR2NJot01)
- [Reading and parsing JSON in Python (YouTube)](https://youtu.be/-51jxlQaxyA?si=QMJzhprYPecOiAFo)
- [Calling APIs from Python (YouTube)](https://youtu.be/JVQNywo4AbU?si=51DgcE2ipUmYwePX)
- [What is ETL? (YouTube)](https://youtu.be/rnmoT0P6Oyg?si=LAgZc6m7sghIBekc)
- [Writing files and pandas walkthrough (YouTube)](https://youtu.be/DkjCaAMBGWM?si=quuAammngcZMX1rg)
- [W3Schools: Python file handling](https://www.w3schools.com/python/python_file_handling.asp)
- [Python docs: reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python docs: csv module](https://docs.python.org/3/library/csv.html), [json module](https://docs.python.org/3/library/json.html), [xml.etree.ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html), [sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [OAIC: Australian Privacy Principles](https://www.oaic.gov.au/privacy/australian-privacy-principles)
- [OAIC: Notifiable Data Breaches scheme](https://www.oaic.gov.au/privacy/notifiable-data-breaches)
- [ACMA: Spam rules](https://www.acma.gov.au/avoid-sending-spam)
- [Choose a License (open-source licences explained)](https://choosealicense.com/)
- [pandas: 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)

## Facilitator notes

**Priorities and timing**

- This week is overloaded in the original 6-hour session plan. Protect the file I/O content (C15). It's a mandatory assessment criterion and the AT1 brief's crash resistant requirement depends on it. Treat APIs, SQL, ETL and pandas as a demo-only tour. If the live session runs over, cut the tour to 5 minutes and point to the lesson notes.
- The delivery plan's SQL activity assumed a teacher-provided Microsoft SQL Server database. The online version uses SQLite (no setup). If you have a SQL Server instance available, demo `pyodbc` in the tour and stress keeping credentials out of code.
- The legislation content is a mapping requirement (Q15) and was flagged in the delivery notes as low priority. 5 minutes of discussion plus the lesson reading is enough. Professionals often bring useful real examples from their own organisations.
- The API example needs internet and depends on a third-party service. Have a screenshot or the output ready in case it's down.

**Common misconceptions and bugs**

- Using `"w"` when they mean `"a"`, which wipes the file on every add. Demo this deliberately in the live session.
- Forgetting `"\n"` when writing, so everything lands on one line. Then the loader reports one giant malformed line.
- Forgetting `strip()`, so the last field contains `"38.50\n"`. `float()` actually tolerates the trailing newline, but string comparisons (categories, descriptions) fail mysteriously.
- Treating values read from files as numbers: `"38.50" + "120.00"` gives `"38.50120.00"`.
- Wrong working directory: the file is "not found" because VS Code ran the script from a different folder. Get students to open the project folder and print `os.getcwd()`.
- Saving only on exit. The program "works" in testing but loses data on a crash, so it fails the requirement. The Ctrl+C test in the project build exposes this.
- Students on locked-down work laptops may not be able to `pip install pandas`. The extension is optional; they can use Google Colab (no install) with dummy data only.

**Knowledge check answers**

1. C) `"a"` (append).
2. Reading the file in order from the beginning to the end, one line (or record) at a time, without jumping to a particular position.
3. For example: `parts = line.strip().split("|")` then `amount = float(parts[3])`.
4. Check first with `os.path.exists(filename)` and return an empty list if it's missing; or wrap the open in `try` / `except FileNotFoundError` and return an empty list. (Creating an empty file when it's missing is also acceptable.)
5. If the program crashes, the power goes out or the user closes the window, anything only held in memory is lost. Saving on each add means at most the current entry is lost. This meets a crash resistance requirement.
6. C) JSON. It supports nested lists and dictionaries and is the standard format for web APIs.
7. Any two, with an implication, for example: Privacy Act 1988 / APPs (collect only what's needed, store securely, don't put real data in test files or public repos); NDB scheme (a leaked file may need to be reported); organisational information security policy (no hardcoded passwords, approved storage only); data retention policy (archive or delete after the set period); coding standards (PEP 8 and house rules). State privacy laws are acceptable for public sector contexts.
8. Extract, Transform, Load. Bad rows should be logged with where they were found (file and line/row) and either fixed or set aside, not silently dropped, and the raw source should be left unchanged.

**Try it answers**

- Lesson 5.1 (to-do file): solution in `code/week5/tryit_5_1_todo.py`. Running it twice still shows 4 tasks, because the first block opens with `"w"`, which wipes the file each run before appending. This is a good discussion point about choosing modes.
- Lesson 5.3 (save pseudocode): for example `PROCEDURE save_expense(filename, expense)`, `OPEN filename FOR APPENDING`, `SET line TO date + "|" + description + "|" + category + "|" + amount`, `WRITE line + newline`, `CLOSE file`. The desk check should show an empty file, then one line, then two lines, each ending in a newline.
- Lesson 5.4 (txt to JSON): `code/week5/tryit_5_4_txt_to_json.py`.
- Lesson 5.5 (policy): answers vary. Look for a named policy, where it's published, and one concrete coding rule (for example, "personal data must not be stored on removable media" or "passwords must not be stored in plain text").
- Lesson 5.6 (SQLite Travel query): `cursor.execute("SELECT description, amount FROM expense WHERE category = ?", ("Travel",))` then `print(cursor.fetchall())`. Note the trailing comma: the parameters must be a tuple.

**Code files for this week** (all in `code/week5/`, verified on Python 3.12): `01_write_read_append.py`, `02_first_run_safe.py`, `03_file_formats.py`, `04_api_request.py` (needs internet), `05_sqlite_demo.py`, `06_mini_etl.py`, `07_pandas_extension.py` (needs pandas), `tryit_5_1_todo.py`, `tryit_5_4_txt_to_json.py`, `expense_tracker.py` (end of Week 5 project). The example scripts create small data files in the folder they're run from. Suggest students run them in a separate practice folder.
