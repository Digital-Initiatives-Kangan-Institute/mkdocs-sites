# Programming Bootcamp – Online Course Guide

**22669VIC Certificate IV in Data Foundations**
**ICTPRG302 Apply introductory programming techniques | ICTPRG435 Write scripts for software applications**

Delivery: Online, 6 weeks × 4 hours per week (24 hours of learning), designed for working professionals.

## Who this course is for

You are already working in a professional role. You may have used spreadsheets, reports or business systems, but not necessarily written code. This course is built around that reality:

- **Flexible first.** Three of your four hours each week are self-paced. You can do them in the evening, at lunch, or across a weekend.
- **One live hour.** A 60-minute live online workshop each week is where we demo, unpack problems and answer questions. It is recorded for anyone who can't attend.
- **Work-relevant.** Every week has an "At work" connection. You'll learn programming by automating the kind of small, repetitive tasks that turn up in real jobs.
- **Assessment-ready.** Everything you build and practise lines up directly with the two assessment tasks. Nothing is busywork.

## Pre-Test
In the task section you'll find a **pre-test**. It is not assessed, but it helps you and your teacher see what you already know, so you can focus on the skills that matter most.

It is recommended that you attempt the pre-test before Week 1.  This will help you gauge your proficiency with the requirements for this Python course.  Don't worry if you don't know how to do parts or the whole thing.  The pre-test is designed to help you identify your strengths and weaknesses, so you can focus on the areas that need improvement during the course.

## The practice project: Team Expense Tracker

Across the six weeks you will build one small console application step by step. It is designed to practise **every skill the practical assessment requires**, using a different scenario, so you go into the assessment having already done it all once.

**Scenario:** A small office team logs their work expenses (taxis, catering, stationery) in a shared spreadsheet that keeps getting broken. Your manager has asked you to write a simple Python console tool instead.

**Requirements:**

1. Add an expense with a description, category and amount (excluding GST).
2. List all expenses in the order they were entered.
3. Show the total spend for each category.
4. Show the grand total including GST (GST = 10%, so total incl. GST = total × 1.1).
5. Search expenses by a word in the description (not case-sensitive).
6. Save each expense to a text file as soon as it's added, and reload saved expenses when the program starts, so nothing is lost in a crash.
7. Provide a menu option to close the period: archive the current file and start fresh.
8. Exit from the menu.

| Week | Project step |
|---|---|
| 1 | Requirements list, pseudocode and desk check for "add expense" and "show total". Set up Python, VS Code, Git and a GitHub repo. |
| 2 | First script: variables, input, the GST formula, an if/elif menu choice, `import datetime`, comments and PEP 8 style. Weighted decision matrix for one syntax choice. |
| 3 | Menu loop with `while`, input validation with `try`/`except`, and debugging with a VS Code breakpoint (screenshot). |
| 4 | Refactor into functions. Store expenses as a list of dictionaries; category totals in a dictionary; string cleaning and search. |
| 5 | Save to and load from `expenses.txt`; export to CSV/JSON. Extension: summarise expenses with pandas in a Jupyter notebook. |
| 6 | Unit tests, a test plan (including a GST formula test case), review using the organisational procedure, README, feedback and final commit. |

## Weekly schedule at a glance

| Week | Theme | Key topics | Assessment links |
|---|---|---|---|
| 1 | Thinking like a programmer | Course and assessment overview; reading requirements and asking questions; algorithmic problem solving; sequence, selection, iteration; pseudocode and desk checks; scripting languages, protocols and object model; choosing a platform and IDE; installing Python, VS Code, virtual environments, Git/GitHub; Hello World | C01–C04, C06; Q01–Q06 |
| 2 | Python fundamentals and decisions | Syntax and PEP 8; variables, data types, operators and expressions; input/output; if / if-else / if-elif-else; logical operators; importing library functions; commenting; weighted decision matrix | C05, C07–C10, C12, C13; Q07–Q11, Q16–Q18 |
| 3 | Loops, errors and debugging | for and while loops; break/continue; combining sequence, selection and iteration; iteration in pseudocode and desk checks; exceptions and try/except; debugging techniques and breakpoints | C03, C04, C13, C20; Q12, Q19, Q20 |
| 4 | Functions, scope, data structures and strings | User-defined functions and decomposition; local vs global scope; lists, tuples, dictionaries, sets; string slicing, concatenation, formatting and methods | C11, C14, C16; Q13 |
| 5 | Working with files and data | Sequential file read/write; txt, csv, json, xml formats; parsing; organisational and legislative requirements; intro to APIs, SQL (sqlite3), ETL, pandas and Jupyter | C15; Q15 |
| 6 | Testing, SDLC and assessment readiness | Types of testing; unittest; writing and executing a test plan; reviewing/debugging/documenting to organisational procedure; SDLC; presenting work, acting on feedback; Git commit and submission | C17–C23; Q14, Q21 |

## Assessment

You must be assessed as Satisfactory in both tasks.

| Task | Method | What it involves | When |
|---|---|---|---|
| AT1 Practical | Supervised practical observation | Plan, design, build, test and present a small Python console application (a Bingo number generator) from a brief. Includes requirements record, pseudocode, desk check, decision matrix, script, test plan, debugging screenshot, feedback and GitHub submission. | Supervised assessment session after Week 6 (Session 7). Session 8 is reserved for resubmissions and catch-up. |
| AT2 Short Answer | Written, open book, in your own time (~2–3 hrs) | 21 short-answer questions on scripting languages, IDEs, data types, operators, syntax, constructs, data structures, SDLC, legislation, style guide, comments, debugging and testing. | Released Week 4, due end of Week 6. |

**Tip:** Each week's guide has an "Assessment links" box. If you keep your logbook notes against those codes, AT2 almost writes itself, and the Expense Tracker gives you a rehearsal for AT1.

## What you need

- A laptop or desktop computer (Windows, macOS or Linux) you can install software on. Work laptops often block installs, so check this in Week 1.
- Internet access and a headset/microphone for live workshops.
- Free accounts: GitHub (github.com). Optional: a generative AI tool such as ChatGPT or Microsoft Copilot for the suggested practice prompts.
- Software (installed in Week 1): Python 3.12+, Visual Studio Code with the Python extension, Git.

## Using generative AI in this course

Each week suggests AI prompts for generating extra practice exercises and getting feedback on your own work. Use AI as a **tutor, not a ghost-writer**: attempt the problem yourself first, then ask for feedback. Assessments must be your own work, and AT1 is completed under supervision, so the skills need to be in your head and your fingers.

