# Introduction to Code Review & Coding Standards

[Starter Coding Standards](./starter_standards.md){target="_blank"} – a one-page reference for the most important rules

---

## Learning objectives

By the end of this session, learners will be able to:

1. Explain why teams review code and what a reviewer looks for
2. Describe what PEP 8 is and apply the team's Starter Coding Standards
3. Prepare a pull request that is easy to review
4. Write review comments that are specific, kind and helpful
5. Use GitHub's review features to comment, suggest changes, approve and merge
6. Respond to feedback professionally

---

## 1. Recap: where code review fits (5 min)

You already know GitHub flow:

```
main ──●────────────────────────────●──── (always working)
        \                          /
         ●── feature/add-books ──●
              commit  commit   PR → review → merge
```

So far, opening a PR has mostly meant clicking **Merge** yourself. In a team, **the PR is where the code gets reviewed**: nothing reaches `main` until at least one other person has read it and approved it.

> **Ask the group:** You've merged your own PRs before. What could go wrong if every developer on a team did that?

---

## 2. Why code review? (10 min)

Code review is a teammate reading your changes **before** they're merged, to improve the code and share knowledge.

| Benefit | What it means in practice |
|---|---|
| **Catch bugs early** | A bug found in review takes minutes to fix. The same bug found by users takes much longer |
| **Share knowledge** | At least two people understand every change |
| **Consistency** | The code reads as if one person wrote it |
| **Learning** | Everyone learns from each other, in both directions |
| **Security** | A second person spots things like passwords left in the code |

### What code review is *not*

- **Not** a chance to show off or catch people out
- **Not** a replacement for testing
- **Not** about personal taste. That's what the team's coding standards are for
- **Not** personal. You review **the code**, not the person

### What reviewers look for (most important first)

1. **Does it work?** Does it do what the PR says? What happens with bad input?
2. **Is it safe?** No passwords or keys in the code
3. **Is it clear?** Could someone else understand and change it?
4. **Does it follow our standards?** Names, layout, FastAPI conventions

> **Key idea:** Start at the top of the list. Neatly formatted code that crashes is still broken.

---

## 3. Coding standards and PEP 8 (20 min)

### What are coding standards?

**Coding standards** are a team's agreed rules for how code is written: how things are named, how code is laid out, how errors are handled.

Why bother?

- Code is **read** far more often than it is written
- Everyone's code looks the same, so it's easier to read and change
- Reviews can focus on whether the code **works**, not on arguments about spacing
- New team members get up to speed faster

### What is PEP 8?

[PEP 8](https://peps.python.org/pep-0008/) is the **official style guide for Python**. A PEP ("Python Enhancement Proposal") is a design document for the Python language; PEP 8 is the one about how Python code should look.

- Nearly every Python team uses it as a starting point
- Code that follows PEP 8 looks familiar to any Python developer
- It's long, so most teams pick out the important parts, and then add a few rules of their own

That's what our **[Starter Coding Standards](Starter%20Coding%20Standards.md)** handout does:

- **Part A:** the PEP 8 essentials
- **Part B:** a few team rules, including FastAPI conventions
- **Part C:** a checklist to use when writing and reviewing code

### Walk through the handout (15 min)

Hand out the Starter Coding Standards and go through it together. Spend most of the time on the rules learners will hit most often:

| Rule | ✅ Do | ❌ Don't |
|---|---|---|
| **Indentation:** 4 spaces | `····return total` | 2 spaces or tabs |
| **Line length:** 79 characters max | wrap inside brackets | very long lines |
| **Blank lines:** 2 between top-level functions | | functions squashed together |
| **Imports:** at the top, one per line, no `*` | `import os` / `import json` | `import os, json`, `from fastapi import *` |
| **Whitespace:** after commas, around `=` | `x = add(1, 2)` | `x=add( 1,2 )` |
| **Functions and variables** | `get_user`, `user_name` | `GetUser`, `userName` |
| **Classes** | `BookCreate` | `book_create` |
| **Constants** | `MAX_ITEMS = 50` | `maxItems = 50` |
| **Checking for `None`** | `if user is None:` | `if user == None:` |
| **Exceptions:** catch specific ones | `except ValueError:` | `except:` |
| **Docstrings** on functions | `"""Return all books."""` | *(nothing)* |
| **FastAPI paths:** plural nouns, no verbs | `GET /books` | `GET /getBooks` |
| **FastAPI errors:** use `HTTPException` | `raise HTTPException(status_code=404, ...)` | `return {"error": "not found"}` |

> **Ask the group:** Why does `return {"error": "not found"}` cause problems? *(It's sent with status 200, "OK", so the client thinks it worked.)*

---

## Exercise 1: Spot the issues (15 min)

**Individually (8 min):** Read the FastAPI code below. Using the **Starter Coding Standards checklist**, list every issue you can find. For each one, note **which rule** it breaks.

**As a group (7 min):** Go round the room, one issue each, until the list is done. Then ask: which issues could cause a **bug**, and which are **style**?

```python
from fastapi import FastAPI
import os, sys
from fastapi import *

app = FastAPI()
maxItems = 50
items = []

@app.get("/getItems")
def GetItems():
    return items
@app.post("/items")
def add_item(Name, price):
    if len(items) >= maxItems: return {"error":"too many items"}
    l = {"name" : Name,"price":price}
    items.append( l )
    print("added")
    return l

@app.get("/items/{item_id}")
def get_item(item_id: int):
    try:
        return items[item_id]
    except:
        return None
```

<details>
<summary><b>Facilitator answer key</b> (click to expand)</summary>

**Style (PEP 8)**

| # | Issue | Rule |
|---|---|---|
| 1 | `import os, sys`: two imports on one line, and neither is used | A4 Imports |
| 2 | `from fastapi import *`: wildcard import (and `FastAPI` is already imported) | A4 Imports |
| 3 | `maxItems`: a constant should be `MAX_ITEMS` | A6 Naming |
| 4 | Only one blank line (or none) between functions; should be two | A3 Blank lines |
| 5 | `GetItems`: function names should be `snake_case` (`get_items`) | A6 Naming |
| 6 | `Name`: parameters should be lower case (`name`) | A6 Naming |
| 7 | `l`: a single-letter name, and it looks like `1` | A6 Naming |
| 8 | `if ...: return ...` on one line | A8 Conditions |
| 9 | `{"name" : Name,"price":price}`: space before a colon, missing spaces after colon and comma | A5 Whitespace |
| 10 | `items.append( l )`: spaces just inside the brackets | A5 Whitespace |
| 11 | `except:`: a bare except | A9 Exceptions |

**Team rules and FastAPI**

| # | Issue | Rule |
|---|---|---|
| 12 | `/getItems`: has a verb in the path; should be `GET /items` | B2 FastAPI |
| 13 | `add_item(Name, price)` takes loose values, not a Pydantic model. They become query parameters, and `price` arrives as text | B2 FastAPI |
| 14 | No type hints on `add_item` or `GetItems` | B1, B2 |
| 15 | Leftover `print("added")` | B1 |
| 16 | No docstrings on any endpoint | A7, B2 |
| 17 | Returns `{"error": ...}` with status 200 instead of raising `HTTPException` | B2 FastAPI |
| 18 | POST should return status 201 | B2 FastAPI |

**Bugs** (the most important finds!)

| # | Issue |
|---|---|
| 19 | `get_item` returns `None` when the item doesn't exist. The client gets status 200 and `null` instead of a 404 |
| 20 | `item_id` is used as a **list position**, so `GET /items/-1` returns the **last** item instead of "not found" |
| 21 | The bare `except:` hides **any** error, not just "item not found" |

**Discussion point:** The style issues are the quickest to spot, but #19–21 are the ones that would cause real problems for users. A good reviewer checks both.

**A cleaned-up version for reference:**

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

MAX_ITEMS = 50


class Item(BaseModel):
    name: str
    price: float


items: list[Item] = []


@app.get("/items")
def get_items() -> list[Item]:
    """Return all items."""
    return items


@app.post("/items", status_code=201)
def add_item(item: Item) -> Item:
    """Add a new item."""
    if len(items) >= MAX_ITEMS:
        raise HTTPException(status_code=400, detail="Too many items")
    items.append(item)
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int) -> Item:
    """Return a single item by its position in the list."""
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]
```

</details>

---

## 4. Authoring a good PR (5 min)

The author has the biggest influence on how good a review is. **Make your PR easy to review.**

### Keep it small

One PR = one change. Small PRs get read properly; huge PRs get a quick "Looks good 👍" because nobody can take it all in.

### Review your own PR first

Before asking for a review, open the **Files changed** tab and read your own changes as if you were the reviewer. You'll often spot a leftover `print()` or a messy name.

### Write a useful description

Add this file to the repo, and GitHub will pre-fill every new PR with it.

**`.github/pull_request_template.md`**

```markdown
## What does this PR do?
<!-- One or two sentences -->

## How to test it
<!-- e.g. Run the app, open /docs, try POST /books -->

## Checklist
- [ ] I have read through my own changes
- [ ] My code follows the Starter Coding Standards
- [ ] I have tested it, including what happens with bad input
- [ ] No leftover print() calls, commented-out code or passwords
```

---

## 5. Reviewing well (10 min)

### How to approach a review

1. **Read the description.** What is this PR *supposed* to do?
2. **Read the code**, using the Starter Coding Standards checklist
3. **Run it if needed.** Pull the branch, start the app and try it in `/docs`
4. **Be timely.** Someone is waiting on you; aim to review within a day

### Writing good comments

Good review comments are:

- **About the code, not the person.** "This function…" rather than "You…"
- **Specific.** Say exactly what to change
- **Explained.** Give the *why*, so the author learns something
- **Labelled**, so the author knows how important it is
- **Balanced.** Point out good work too

Start each comment with a label:

| Label | Meaning | Must be fixed? |
|---|---|---|
| `issue:` | Something is wrong | Yes |
| `suggestion:` | An idea to improve it | Up to the author |
| `question:` | I don't understand something | Needs an answer |
| `nit:` | A tiny thing (a "nitpick") | No |
| `praise:` | Something done well | No |

### Comment examples

| ❌ Unhelpful | ✅ Helpful |
|---|---|
| "This is wrong." | "**issue:** If the book doesn't exist, this returns a message with status 200, so the client thinks it worked. Could we `raise HTTPException(status_code=404)` instead?" |
| "Why did you do it like this??" | "**question:** What should happen if someone asks for book `-1`? I think it returns the last book at the moment." |
| "Bad name." | "**nit:** Our standard is `snake_case` for functions, so `addBook` → `add_book`." |
| "LGTM" (without really reading it) | "Read through all of `main.py` and tried it in `/docs`. Just the two issues above." |
| *(nothing positive)* | "**praise:** Nice use of a Pydantic model here. The `/docs` page shows exactly what to send." |

### GitHub review features

| Feature | How to use it |
|---|---|
| **Line comments** | In *Files changed*, hover over a line and click the blue **+** |
| **Start a review** | Collects your comments and sends them together, so the author gets one notification instead of ten |
| **Suggested changes** | Click the **±** icon in a comment box to propose exact code. The author can accept it with one click |
| **Finish your review** | Choose **Comment** (feedback only), **Approve** (good to merge) or **Request changes** (must be fixed first) |
| **Resolve conversation** | Click once a comment has been dealt with |

A suggested change looks like this in the comment box:

````markdown
**nit:** Functions should be snake_case:

```suggestion
def add_book(new_book: Book):
```
````

### Requiring a review before merging

To make reviews compulsory, go to the repo's **Settings → Branches** (or **Settings → Rules → Rulesets**) and protect `main`:

- ✅ Require a pull request before merging
- ✅ Require **1 approval**

Now nobody can merge their own work to `main` without someone else approving it.

---

## 6. Responding to feedback & wrap-up (5 min)

### Receiving a review

- **Assume good intent.** The reviewer is trying to help the code, not attack you
- **Reply to every comment**, even if it's just "Done ✅"
- **It's OK to disagree.** Explain your reasoning politely. If it goes back and forth more than twice, talk in person
- **Don't take it personally.** Everyone gets review comments, including senior developers
- **Say thanks** when someone catches a real bug

### Code review checklist (take-away)

**As an author**
- [ ] My PR is small and does one thing
- [ ] I've read through my own changes in *Files changed*
- [ ] My description says what it does and how to test it
- [ ] My code follows the Starter Coding Standards

**As a reviewer**
- [ ] I read the description first
- [ ] I checked it works, including bad input
- [ ] I checked it against the Starter Coding Standards
- [ ] My comments are labelled, specific, explain *why*, and include praise
- [ ] I reviewed it within a day

### Reflection questions

1. Which PEP 8 rule do you break most often? How will you remember it?
2. Which matters more in a review: a naming issue or a missing 404? Why?
3. How would you give feedback to someone more experienced than you?

---

## Tools for later

This session is about building the habit of reviewing carefully by hand. As you move into team projects, tools can take over the repetitive checks so human reviewers can focus on whether the code works. You don't need any of these yet, but you'll see them in most professional teams.

**Linters and formatters** check PEP 8 and common mistakes automatically.
- [Ruff](https://docs.astral.sh/ruff/): fast Python linter and formatter
- [Black](https://black.readthedocs.io/): Python formatter
- [mypy](https://mypy-lang.org/): checks type hints

**Automation** runs checks for you before code can merge.
- [pre-commit](https://pre-commit.com/): runs checks every time you commit
- [GitHub Actions](https://docs.github.com/en/actions): runs checks and tests on every PR

**Security and quality scanners**
- [GitHub code scanning / CodeQL](https://docs.github.com/en/code-security/code-scanning) and secret scanning
- [Dependabot](https://docs.github.com/en/code-security/dependabot): flags vulnerable dependencies
- [SonarQube](https://www.sonarsource.com/products/sonarqube/) and [Snyk](https://snyk.io/)

**AI code review assistants** comment on PRs automatically, summarise changes and suggest fixes.
- [GitHub Copilot code review](https://docs.github.com/en/copilot/using-github-copilot/code-review/using-copilot-code-review)
- [CodeRabbit](https://www.coderabbit.ai/)
- [Claude Code](https://docs.claude.com/en/docs/claude-code/github-actions) (GitHub Actions integration)
- [Qodo](https://www.qodo.ai/), [Greptile](https://www.greptile.com/) and [Cursor Bugbot](https://cursor.com/bugbot)

> **A note on AI reviewers:** They're useful as a first pass, but they can miss things, flag non-issues, and don't know your team's context. Treat their comments like any other reviewer's: check them, and don't merge just because the bot was happy. A human still owns the approval.

---

## Timing options

**60-minute version**
- Shorten section 2 to a 5-minute discussion
- Section 3: walk through only the quick-reference table, and leave the full handout for learners to read afterwards
- Exercise 1: whole group only (10 min), facilitator leads
- Exercise 2: skip Part C; authors reply to comments out loud in the debrief

**120-minute version**
- Give learners 10 minutes to read the full handout individually before the walkthrough
- Exercise 2: swap partners and do a second round on learners' **own** earlier FastAPI code (20 min)
- Finish with a group discussion: what would **you** add to the Starter Coding Standards? (10 min)

---

## Further reading

- [PEP 8: Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/)
- [FastAPI: Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)
- [Conventional Comments](https://conventionalcomments.org/) (the comment labels used in section 5)
- [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)
