# Week 1: Thinking like a programmer

## This week at a glance

| Block | Time | Mode | This week |
|---|---|---|---|
| 1. Prepare | 20 min | Self-paced | Read the course overview, skim the two assessment tasks, check you can install software on your computer |
| 2. Live workshop | 60 min | Live online (recorded) | Course walkthrough, algorithm puzzles, pseudocode and desk check demo, setup Q&A |
| 3. Learn & practise | 100 min | Self-paced | Lessons 1.1–1.7: requirements, algorithms, pseudocode, desk checks, scripting languages, IDEs, installing your tools, Hello World |
| 4. Project build | 45 min | Self-paced | Expense Tracker step 1: requirements record, pseudocode, desk check, GitHub repo |
| 5. Check & reflect | 15 min | Self-paced | Knowledge check, logbook entry, introduce yourself in the forum |

## Learning outcomes

By the end of this week you will be able to:

- explain how this course and its two assessment tasks fit together
- read a short software brief and pull out clear, numbered requirements
- use listening and questioning techniques to confirm what a client actually needs
- break a problem into steps using sequence, selection and iteration
- write simple pseudocode using standard keywords
- desk check an algorithm with a trace table to find logic errors before you write code
- describe the main characteristics of scripting languages, and name protocols and the object model used by Python
- explain what to consider when choosing a development platform and an IDE
- install Python, VS Code, a virtual environment and Git, and run your first Python script
- create a GitHub repository, then clone, commit and push to it

## Prepare (before the live workshop)

Allow about 20 minutes.

1. Read the **Course Guide** (the overview document), especially "How each week works" and the assessment table.
2. Skim both assessment tasks: the **AT1 Practical** and the **AT2 Short Answer**. Don't try to understand everything yet. Just notice what you'll be asked to produce. In AT1 that's a requirements record, pseudocode, a desk check, a decision matrix, a script, a test plan, a debugging screenshot and a GitHub repo.
3. **Check your computer.** Can you install software on it? Many work laptops block this. If yours does, plan to use a personal computer, or ask your IT team for Python, VS Code and Git to be installed.
4. Read [Python Introduction (W3Schools)](https://www.w3schools.com/python/python_intro.asp). It's short and gives you a feel for the language.

> **Tip:** Make a folder now called `python-bootcamp` somewhere easy to find, such as your Documents folder. Everything for this course goes in there.

## Lessons

### Lesson 1.1 Reading a brief and asking good questions

Every piece of software starts with someone describing a problem. Usually that description is incomplete, ambiguous, or mixes what they want with how they think it should be done. Your first job as a developer is to turn it into a clear list of **requirements**.

**Reading strategies for a brief**

- **Skim first, then read closely.** Skim for the big picture (who is it for, and what problem does it solve?), then read line by line.
- **Highlight the verbs.** Words like *add*, *list*, *calculate*, *save*, *search* usually point to a function the software must perform.
- **Look for numbers and limits.** "Amount excluding GST", "1 to 100", "10%". These become rules your code must follow, and things to test.
- **Separate the what from the how.** "The user can see a total" is a requirement. "Put the total in a red box" is a design preference.
- **Look for what's missing.** What happens if the user types a letter instead of a number? What if there's no data yet? Write those down as questions.
- **Use the sample output.** If the brief includes example screens or output, read them as carefully as the text. They often reveal requirements the text forgot to mention.

**Listening and questioning techniques**

When you talk to the client (in AT1, your assessor plays this role):

- **Open questions** gather information: "Who will use this program?" "What happens at the end of a month?"
- **Closed questions** confirm details: "Should amounts include GST, yes or no?"
- **Paraphrase back** to check understanding: "So what I'm hearing is that the file must be saved every time an expense is added, not just when the program closes. Is that right?"
- **Use the client's language, not jargon.** Say "the program remembers previous entries", not "persistent state in a flat file", unless you know they're technical.
- **Write it down** and number each requirement so everyone can refer to it ("Requirement 4 is about GST").

> **At work:** You already do this when someone sends you a vague email request. Writing "Just to confirm, you need X by Friday in format Y?" is requirements gathering.

> **Try it:** Your manager says: "Can you make something that tracks who's borrowed the office laptops?" Write three open questions and two closed questions you'd ask before starting.

### Lesson 1.2 Solving problems algorithmically

An **algorithm** is a precise, step-by-step set of instructions for solving a problem. Recipes, assembly instructions and your morning routine are all algorithms. Computers are very literal. They do exactly what you say, in exactly the order you say it, so algorithms need to be unambiguous.

**Puzzle 1: The water jugs.** You have a 5-litre jug and a 3-litre jug, both empty, and a tap. Neither jug has markings. How can you measure exactly 4 litres?

Have a go before reading on. One solution:

1. Fill the 5 L jug (5, 0).
2. Pour from the 5 L into the 3 L until it's full (2, 3).
3. Empty the 3 L jug (2, 0).
4. Pour the 2 L from the 5 L jug into the 3 L jug (0, 2).
5. Fill the 5 L jug (5, 2).
6. Pour from the 5 L into the 3 L until it's full. Only 1 L fits, leaving 4 L in the 5 L jug (4, 3).

Notice what you did: you kept a record of the **state** (how much is in each jug) after every step. That's exactly what a desk check does later in this week.

**Puzzle 2: Making a cup of tea.** Write instructions a robot could follow. Most people's first attempt forgets things like "check the kettle has water" or "if the person wants milk, add milk". Those missing checks are the bugs in your algorithm.

**Puzzle 3: Sorting.** You're handed ten numbered cards face down and can only look at two at a time. How do you put them in order? You'll probably invent something like: compare neighbours, swap if out of order, and repeat until no swaps are needed. That's a real algorithm called *bubble sort*.

**Problem-solving techniques you can reuse**

- **Decompose:** break a big problem into smaller ones ("add an expense" and "show a total" are separate problems).
- **Work an example by hand:** solve it with real numbers on paper before generalising.
- **Look for patterns:** if you're doing the same thing repeatedly, that's a loop.
- **Look for decisions:** if the next step depends on something, that's a selection.
- **Check the edges:** what if the list is empty? What if the number is zero or negative?

> **Try it:** Write a numbered algorithm for "approve an expense claim": if it's under $100 a team leader can approve it; otherwise it goes to the manager; receipts are required for every claim.

### Lesson 1.3 Sequence, selection and iteration, and writing pseudocode

Every algorithm, no matter how complex, is built from three building blocks.

| Construct | What it means | Everyday example |
|---|---|---|
| **Sequence** | Steps happen one after another, in order | Boil water, then pour it, then add the tea bag |
| **Selection** | A decision: do one thing or another depending on a condition | If the person wants milk, add milk |
| **Iteration** (repetition) | Repeat steps while a condition is true, or for each item in a group | Stir until the sugar dissolves; for each cup, pour tea |

**Pseudocode** is a way of writing an algorithm in structured English. It looks a bit like code but doesn't follow any one language's rules, so you can focus on logic instead of syntax. There's no single official standard, but these conventions are widely used and are what we'll use in this course:

| Keyword | Use |
|---|---|
| `START` / `END` | Beginning and end of the algorithm |
| `INPUT` | Get data from the user |
| `OUTPUT` (or `DISPLAY`) | Show something to the user |
| `SET x TO value` | Store a value in a variable |
| `IF condition THEN` … `ELSE IF` … `ELSE` … `END IF` | Selection |
| `WHILE condition` … `END WHILE` | Repeat while the condition is true |
| `FOR EACH item IN list` … `END FOR` | Repeat once for every item |
| `CALL name` | Run another named routine (we'll use these from Week 4) |

Rules of thumb:

- One action per line.
- Indent everything inside an IF, WHILE or FOR block.
- Use meaningful names such as `total_amount`, not `x`.
- Every IF, WHILE and FOR has a matching END.

**Worked example: approving an expense claim**

```text
START
    INPUT amount
    INPUT has_receipt
    IF has_receipt = "no" THEN
        OUTPUT "Rejected: a receipt is required"
    ELSE IF amount < 100 THEN
        OUTPUT "Send to team leader for approval"
    ELSE
        OUTPUT "Send to manager for approval"
    END IF
END
```

This uses **sequence** (two inputs, then a decision) and **selection** (IF / ELSE IF / ELSE). Now let's add **iteration**, so the program handles several claims until the user types 0:

```text
START
    INPUT amount
    WHILE amount <> 0
        IF amount < 100 THEN
            OUTPUT "Team leader approval"
        ELSE
            OUTPUT "Manager approval"
        END IF
        INPUT amount
    END WHILE
    OUTPUT "Finished"
END
```

Notice that `INPUT amount` appears twice: once before the loop (so the WHILE has something to check) and again at the bottom of the loop (so it eventually changes and the loop can stop). Forgetting the second one creates an **infinite loop**, one of the most common beginner bugs.

> **Try it:** Write pseudocode that asks for the number of hours worked each day for 5 days (use FOR or WHILE), adds them up, and outputs "Overtime" if the total is more than 38, otherwise "Standard week".

> **Assessment link:** In AT1 your pseudocode must include all three constructs: sequence, selection and iteration (C03). Get into the habit of labelling them in the margin when you practise.

### Lesson 1.4 Desk checking with a trace table

A **desk check** means stepping through your algorithm by hand with test data, recording the value of each variable after every step. It's how you find logic errors *before* writing any code, when they're cheapest to fix. The record you keep is called a **trace table**.

**Algorithm to check: total of expenses including GST**

```text
START
    SET GST_RATE TO 0.10
    SET total TO 0
    FOR EACH amount IN amounts
        SET total TO total + amount
    END FOR
    SET total_incl_gst TO total * (1 + GST_RATE)
    OUTPUT total_incl_gst
END
```

**Test data:** amounts = 25.00, 40.50, 12.00. Work out the expected answer independently first: 25 + 40.50 + 12 = 77.50, and 77.50 × 1.1 = 85.25.

| Step | Line being executed | amount | total | total_incl_gst | Output |
|---|---|---|---|---|---|
| 1 | SET total TO 0 | – | 0 | – | |
| 2 | FOR EACH (1st) | 25.00 | 0 | – | |
| 3 | SET total TO total + amount | 25.00 | 25.00 | – | |
| 4 | FOR EACH (2nd) | 40.50 | 25.00 | – | |
| 5 | SET total TO total + amount | 40.50 | 65.50 | – | |
| 6 | FOR EACH (3rd) | 12.00 | 65.50 | – | |
| 7 | SET total TO total + amount | 12.00 | 77.50 | – | |
| 8 | SET total_incl_gst | 12.00 | 77.50 | 85.25 | |
| 9 | OUTPUT | | | | 85.25 |

The output matches the expected result, so the algorithm passes this test.

**Finding a logic error.** Suppose someone had written `SET total TO 0` *inside* the FOR EACH loop. Run the trace table and you'll see `total` reset to 0 on every pass, ending at 12.00 instead of 77.50. The desk check catches it immediately. Record what you found and how you fixed it. That record is evidence for your assessment.

**Good desk-check habits**

- Decide the expected result *before* you trace.
- Use at least one normal case and one edge case (for example, an empty list, so the total should be 0).
- If the result is wrong, note the step where it went wrong, fix the pseudocode, and trace again.

You can check your hand trace against real Python. Here's the same algorithm as code (`code/week1/desk_check_demo.py`). You don't need to understand every line yet:

```python
# desk_check_demo.py - Python version of the "total incl. GST" pseudocode
GST_RATE = 0.10

amounts = [25.00, 40.50, 12.00]   # three expenses (ex-GST)
total = 0

for amount in amounts:
    total = total + amount
    print("Added", amount, "running total is", total)

total_incl_gst = total * (1 + GST_RATE)
print("Total ex GST:", round(total, 2))
print("Total incl GST:", round(total_incl_gst, 2))
```

Output:

```text
Added 25.0 running total is 25.0
Added 40.5 running total is 65.5
Added 12.0 running total is 77.5
Total ex GST: 77.5
Total incl GST: 85.25
```

> **Try it:** Desk check your overtime algorithm from Lesson 1.3 using the hours 8, 8, 9, 8, 7. Then desk check it again with 7, 7, 7, 7, 7.

> **Assessment link:** C04 asks you to evaluate your decisions against the requirements and to identify and amend logic errors while desk checking. Keep your trace tables, including the ones that found mistakes.

### Lesson 1.5 What is a scripting language, and why Python?

**Compiled vs interpreted (scripting) languages**

Languages such as C, C++ and Rust are usually **compiled**. A compiler translates the whole program into machine code before it runs, producing an executable file. **Scripting languages** such as Python, JavaScript, PowerShell and Bash are usually **interpreted**. An interpreter reads and runs the code directly, line by line, without a separate build step.

**Common characteristics of scripting languages**

- **Interpreted at runtime.** No separate compile step; you write the script and run it.
- **Dynamically typed.** You don't declare a variable's type; it's worked out when the code runs (`amount = 25.0` is automatically a decimal number).
- **High-level and concise.** A few lines can do a lot, because memory management and other low-level details are handled for you.
- **Good for automation and "glue".** They're often used to connect other programs, files, databases and web services together.
- **Large standard libraries and ecosystems.** Lots of ready-made code for common jobs.
- **Fast to develop, slower to execute.** Great for productivity; usually slower than compiled code for heavy computation.
- **Portable.** The same script runs on Windows, macOS and Linux wherever the interpreter is installed.

| | Scripting (e.g. Python) | Compiled (e.g. C++) |
|---|---|---|
| Build step | None, run directly | Compile first |
| Speed to write | Fast | Slower |
| Speed to run | Slower | Faster |
| Errors found | Often at runtime | Many at compile time |
| Typical use | Automation, data, web back ends, prototyping | Games, operating systems, embedded devices |

**Protocols Python can use**

A **protocol** is an agreed set of rules for how computers communicate. Python's standard library and popular third-party packages let a script use many of them, for example:

| Protocol | What it's for | How Python accesses it |
|---|---|---|
| HTTP / HTTPS | Web pages and web APIs | `urllib.request` (built in), `requests` package |
| FTP | Transferring files to and from servers | `ftplib` (built in) |
| SMTP | Sending email | `smtplib` (built in) |
| IMAP / POP3 | Reading email | `imaplib`, `poplib` (built in) |
| SSH / SFTP | Secure remote login and file transfer | `paramiko` package |
| TCP / UDP | Low-level network communication | `socket` (built in) |

**Python's object model**

In Python, **everything is an object**: numbers, text, lists, functions, even modules. Each object has a type, data and behaviour (methods). Python uses a **class-based object model**: you define a *class* as a blueprint and create *objects* (instances) from it, with support for inheritance. This differs from JavaScript, which uses a *prototype-based* model where objects inherit directly from other objects. You'll use objects and their methods all the time, for example `"hello".upper()`, even though we won't write our own classes in this course.

> **At work:** If you've ever recorded an Excel macro, you've used a scripting language (VBA). PowerShell scripts that IT teams use to set up user accounts are another everyday example.

### Lesson 1.6 Choosing a development platform and an IDE

**Development platform considerations**

A *development platform* is the combination of language, tools, frameworks and operating system you build on. When choosing one, consider:

- **Project requirements.** What must the software do, and where will it run (console, web, mobile, desktop)?
- **Target environment and compatibility.** Will it run on the user's operating system and hardware?
- **Team skills and learning curve.** Can your team build and maintain it?
- **Cost and licensing.** Free and open source, or paid licences?
- **Community, documentation and support.** Can you find help when you're stuck?
- **Libraries and integration.** Does it connect to the databases, APIs and file types you need?
- **Performance and scalability.** Will it cope with the data volumes involved?
- **Security and organisational standards.** Does it meet your organisation's IT policy?

For this course we're using **Python 3** on your own computer, in the console. It's free, runs everywhere, is easy to read, and dominates data work, which is the focus of your qualification.

**What is an IDE?**

An **Integrated Development Environment** brings everything you need to write code into one application:

- a **code editor** with syntax highlighting and auto-complete
- a way to **run** your code
- a **debugger** for pausing code at breakpoints and inspecting variables (you'll need this for AT1, C20)
- a built-in **terminal**
- **version control** (Git) integration
- **extensions** for languages, linting and formatting

**Purpose:** to make you faster and catch mistakes early.
**Needs:** a supported operating system, enough RAM and disk space (VS Code is light, needing around 1 GB RAM; PyCharm prefers 4–8 GB), the language interpreter installed separately, and permission to install extensions.
**Limitations:** IDEs can be heavy on older machines; they hide some details, so beginners may not understand what's happening underneath; extensions can conflict; and some features need paid licences.

**Common Python IDEs and editors**

| Tool | Notes |
|---|---|
| Visual Studio Code | Free, lightweight, huge extension library, excellent Python and Git support. **We use this in class.** |
| PyCharm | Powerful Python-specific IDE; Community edition is free; heavier on resources |
| IDLE | Comes with Python; very simple; limited features |
| Jupyter Notebook / Lab | Interactive notebooks, great for data analysis (Week 5) |
| Spyder | Scientific/data focus, included with Anaconda |

> **Assessment link:** For C06, Q03 and Q04 you'll need to name your IDE and explain why you chose it. Start a logbook note now: "I chose VS Code because…" and add to it as you use it.

### Lesson 1.7 Setting up your tools and writing Hello World

Allow 30–40 minutes. If you get stuck, post the exact error message in the forum, or bring it to the live workshop.

**Step 1: Install Python**

- **Windows:** download the latest Python 3 from [python.org/downloads](https://www.python.org/downloads/). Run the installer and **tick "Add python.exe to PATH"** on the first screen. Then click Install Now.
- **macOS:** download the macOS installer from [python.org/downloads](https://www.python.org/downloads/) and run it. (macOS may have an older Python; we want the latest 3.x.)

Check that it worked by opening a terminal (Windows: Command Prompt or PowerShell; macOS: Terminal):

```text
Windows:   py --version
macOS:     python3 --version
```

You should see something like `Python 3.12.2`.

**Step 2: Install VS Code and the Python extension**

1. Download and install [Visual Studio Code](https://code.visualstudio.com/).
2. Open VS Code, click the **Extensions** icon (four squares) on the left, search for **Python** (published by Microsoft) and click Install.

**Step 3: Install Git and create a GitHub account**

1. Install Git from [git-scm.com](https://git-scm.com/downloads). On Windows accept the defaults; on macOS, running `git --version` in Terminal will prompt you to install it.
2. Create a free account at [github.com](https://github.com/).
3. Tell Git who you are (once only):

```text
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

**Step 4: Create a GitHub repository and clone it**

A **repository** (repo) is a project folder whose history Git tracks. GitHub stores a copy online.

1. On GitHub click **New repository**. Name it `expense-tracker`, make it **Public**, tick **Add a README file**, and click Create.
2. Click the green **Code** button and copy the HTTPS URL.
3. In VS Code open the Command Palette (Ctrl+Shift+P on Windows, Cmd+Shift+P on Mac), type **Git: Clone**, paste the URL and choose your `bootcamp` folder. Open the cloned folder when prompted.

Alternatively, in a terminal:

```text
cd path/to/bootcamp
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

**Step 5: Create a virtual environment**

A **virtual environment** (venv) is a private copy of Python for one project, so packages installed for one project don't clash with another. In VS Code open a terminal (**Terminal > New Terminal**), make sure you're in the `expense-tracker` folder, then:

```text
Windows:
    py -m venv .venv
    .venv\Scripts\activate

macOS:
    python3 -m venv .venv
    source .venv/bin/activate
```

Your prompt now starts with `(.venv)`. In VS Code, open the Command Palette, choose **Python: Select Interpreter**, and pick the one that shows `.venv`.

> **Watch out:** Don't commit the `.venv` folder to GitHub. Create a file called `.gitignore` in your repo containing one line: `.venv/`

> **Watch out:** On Windows, if activating gives a "running scripts is disabled" error in PowerShell, use Command Prompt instead, or run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

**Step 6: Hello World**

Create a new file called `hello_world.py` and type (don't paste. Typing builds muscle memory):

```python
# hello_world.py - my first Python script
print("Hello, World!")
print("Welcome to the Programming Bootcamp.")
```

Run it by clicking the ▶ (Run Python File) button at the top right, or in the terminal:

```text
python hello_world.py
```

Now a version that uses input (sequence: get data, then use it):

```python
# hello_name.py - asks for a name and greets the user (sequence only)
name = input("What is your name? ")
print("Hello, " + name + "! Welcome to the Programming Bootcamp.")
```

Finally, run `check_setup.py` from the course code folder to confirm you're inside your virtual environment:

```python
# check_setup.py - confirms Python is installed and shows which interpreter is running
import sys

print("Python version:", sys.version.split()[0])
print("Interpreter:", sys.executable)
if sys.prefix != sys.base_prefix:
    print("You ARE inside a virtual environment.")
else:
    print("You are NOT inside a virtual environment.")
```

**Step 7: Commit and push**

**Commit** saves a snapshot of your work with a message; **push** sends it to GitHub. In VS Code use the **Source Control** icon (branch shape): type a message such as "Add hello world", click **Commit** (choose "Yes" to stage all changes if asked), then click **Sync Changes**. Or in a terminal:

```text
git add .
git commit -m "Add hello world and gitignore"
git push
```

Refresh your GitHub page. Your files should be there.

> **Assessment link:** In AT1 you create a public repo, keep all documents in it, and finish with a commit message of `ASSESSMENT COMPLETE` (C23). Practise this cycle every week so it's automatic.

## Project build: Team Expense Tracker – step 1

This week you won't write program code for the tracker. You'll do the planning work that comes first, which mirrors **Part A** of the AT1 Practical. Re-read the Expense Tracker scenario and requirements in the Course Guide.

**Part A: Requirements record (C01, C02)**

Create `requirements.md` (or a Word/Excel file) in your `expense-tracker` repo, and list each requirement in your own words as a numbered table. Here's a start:

| ID | Requirement |
|---|---|
| 1 | The user can add an expense with a description, category and amount (excluding GST) |
| 2 | The user can list all expenses in the order they were entered |
| 3 | … |

Complete the rest from the brief (there are eight). Then write **at least three clarifying questions** you would ask the client and post them in the forum. Examples: "Can an amount be zero or negative?" "Is the category free text or chosen from a list?" Your teacher will answer them as the client.

**Part B: Pseudocode (C03)**

Write pseudocode in `pseudocode.md` for two parts of the program:

1. **Add expense:** input a description, category and amount, then store and display a confirmation.
2. **Show total incl. GST:** go through all stored expenses, total the amounts and output the total multiplied by 1.1.

Then wrap them in a simple menu: repeat until the user chooses Exit. Your pseudocode must contain sequence, selection (choosing a menu option) and iteration (the menu loop and the totalling loop). Here's a skeleton to complete:

```text
START
    SET GST_RATE TO 0.10
    SET expenses TO empty list
    SET choice TO ""
    WHILE choice <> "exit option"
        OUTPUT menu
        INPUT choice
        IF choice = "1" THEN
            ... add expense steps ...
        ELSE IF choice = "4" THEN
            ... total incl GST steps ...
        ELSE IF ...
        END IF
    END WHILE
    OUTPUT "Goodbye"
END
```

**Part C: Desk check (C04)**

Desk check your pseudocode with a trace table, using this test data:

- Add: "Taxi to client", Travel, 42.00
- Add: "Team lunch", Catering, 88.00
- Show total incl. GST (expected: 130.00 × 1.1 = 143.00)
- Exit

Record each step, the variable values and the output. If anything doesn't match the expected result, note the error, fix the pseudocode and trace again. Save the trace table as `desk_check.md` (or a spreadsheet).

**Part D: Commit**

Add `requirements.md`, `pseudocode.md` and `desk_check.md` to your repo, then commit with the message `Week 1 planning documents` and push.

## Practice with generative AI

**Attempt first, then ask.** Use AI to get extra practice and feedback, not to do the thinking for you.

1. Give me a simple problem I can use to practise algorithmic problem solving in pseudocode. The problem must need both selection and iteration. Don't give me the solution yet; I'll ask for it after I've attempted my own.
2. Give me feedback on my pseudocode solution. Check it uses sequence, selection and iteration correctly and point out any logic errors: *paste your pseudocode*
3. What are the main characteristics of scripting languages, and what are the advantages and disadvantages of a scripting language compared to a compiled language? Explain it for a beginner who works in an office.
4. What are the most important factors in selecting a software development platform for a small internal business tool?

> **Tip:** Compare what the AI says with this week's lessons. If they disagree, ask your teacher. AI tools are sometimes confidently wrong.

## Knowledge check

1. Which of these best describes pseudocode? (a) Code that runs in Python (b) A structured, language-independent way of describing an algorithm (c) A debugging tool (d) A type of comment
2. Name the three basic constructs that every algorithm is built from, and give an everyday example of each.
3. What is the purpose of a desk check, and what is the table you record it in called?
4. In this pseudocode, what's wrong? `INPUT amount` / `WHILE amount <> 0` / `OUTPUT amount` / `END WHILE`
5. Give two characteristics of a scripting language.
6. Which Python module would you use to send an email, and which protocol does it use?
7. Is Python's object model class-based or prototype-based?
8. List two things an IDE provides that a plain text editor such as Notepad doesn't.

## Logbook and reflection

Spend 10 minutes writing in your logbook (a document in your repo or OneNote is fine).

1. What did you find hardest in setting up your tools, and how did you solve it?
2. Write two sentences on why you'd choose VS Code (or another IDE) for a small Python project. This is the start of your Q03/Q04 answer.
3. In your own words, list the characteristics of scripting languages, two protocols Python can use, and Python's object model (Q02, Q05, Q06).
4. Where in your current job could a small script save time? Describe one repetitive task.

> **Tip:** Label each note with the assessment code (e.g. "Q02") so you can find it when you complete AT2.

## Resources

- [Python Introduction – W3Schools](https://www.w3schools.com/python/python_intro.asp)
- [Python Getting Started – W3Schools](https://www.w3schools.com/python/python_getstarted.asp)
- [Getting Started with Python in VS Code](https://code.visualstudio.com/docs/python/python-quick-start)
- [Python IDEs overview – Simplilearn](https://www.simplilearn.com/tutorials/python-tutorial/python-ide)
- [Python virtual environments (venv) – official docs](https://docs.python.org/3/library/venv.html)
- [GitHub Hello World guide](https://docs.github.com/en/get-started/start-your-journey/hello-world)
- [Using Git source control in VS Code](https://code.visualstudio.com/docs/sourcecontrol/overview)
- Course code: `code/week1/` (`hello_world.py`, `hello_name.py`, `desk_check_demo.py`, `check_setup.py`)

## Facilitator notes

**Knowledge check answers**

1. (b)
2. Sequence (steps in order, e.g. boil water then pour), selection (a decision, e.g. if they want milk then add milk), iteration (repeat, e.g. stir until dissolved).
3. To step through an algorithm by hand with test data and find logic errors before coding; the record is a trace table.
4. `amount` never changes inside the loop, so if the first input isn't 0 it loops forever. Add `INPUT amount` inside the loop before `END WHILE`.
5. Any two: interpreted at runtime, dynamically typed, high-level/concise, good for automation and glue code, large libraries, portable, faster to write but slower to run.
6. `smtplib`, using SMTP.
7. Class-based. Everything in Python is an object.
8. Any two: syntax highlighting, auto-complete, integrated run, debugger with breakpoints, integrated terminal, Git integration, extensions/linting.

**Try-it answers (indicative)**

- *Laptop loans questions:* Open: "Who borrows laptops and how often?", "What information do you need to know about each loan?", "What should happen when a laptop is overdue?" Closed: "Do you need to record a return date?", "Will more than one person use the program?"
- *Expense approval algorithm:* 1. Get the amount and receipt status. 2. If there's no receipt, reject. 3. Otherwise, if the amount is under $100, send to the team leader. 4. Otherwise send to the manager.
- *Overtime pseudocode:*

```text
START
    SET total_hours TO 0
    FOR day FROM 1 TO 5
        INPUT hours
        SET total_hours TO total_hours + hours
    END FOR
    IF total_hours > 38 THEN
        OUTPUT "Overtime"
    ELSE
        OUTPUT "Standard week"
    END IF
END
```

- *Desk check:* 8+8+9+8+7 = 40 → "Overtime"; 7×5 = 35 → "Standard week". Learners should show total_hours after each pass: 8, 16, 25, 33, 40.
- *Project desk check:* the expenses list grows to two items; the total goes 0 → 42.00 → 130.00; total incl. GST = 143.00. Watch for learners who put `SET total TO 0` outside the option-4 block. That works once but gives a wrong answer if option 4 is chosen twice (the total doubles), which makes a great teaching moment.

**Common misconceptions**

- Thinking pseudocode must be "correct" syntax. Emphasise clarity and consistency over format.
- Forgetting to update the loop variable inside a WHILE, which causes an infinite loop.
- Confusing `=` in comparisons with assignment; in pseudocode we use `SET … TO` for assignment to keep them apart.
- Installing Python but not adding it to PATH on Windows. Reinstall with "Add python.exe to PATH" ticked, or use the `py` launcher.
- Running scripts with the global interpreter instead of the `.venv` one. Show the interpreter picker in the status bar.

**Timing tips**

- Setup is the biggest risk this week. Encourage learners to attempt installation *before* the live workshop and to post errors early. Keep the last 10 minutes of the workshop for setup triage, and offer the 15-minute drop-in afterwards.
- The C01/C02 material is a small part of the competency. Cover it briskly through the role-play rather than lecturing.
- Learners on locked-down work laptops may need an alternative. Online editors such as GitHub Codespaces can be a stopgap, but they need the full VS Code setup before AT1 because the debugger screenshot (C20) is required.
