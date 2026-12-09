# Task: Peer Review a Pull Request

You and your partner will each open a pull request containing some FastAPI code, then review each other's PR on GitHub.

The code you'll be committing has **deliberate problems** in it: some break the Starter Coding Standards, and some are real bugs. As the **reviewer**, your job is to find them and leave helpful comments. As the **author**, your job is to respond to the comments, fix the code and merge.

By the end you will have:

- [ ] Opened a PR and asked your partner to review it
- [ ] Reviewed your partner's PR, with labelled comments and a suggested change
- [ ] Responded to every comment on your own PR
- [ ] Fixed your code and merged your PR after it was approved

---

## Part A: Open your PR 

1. On GitHub, create a new repository called `code-review-practice`. Tick **Add a README file**.
2. Add your partner as a collaborator: **Settings → Collaborators → Add people**. Your partner needs to accept the invite (check your email or GitHub notifications).
3. Clone the repo to your computer and create a branch:

   ```bash
   git clone https://github.com/<your-username>/code-review-practice.git
   cd code-review-practice
   git switch -c feature/books
   ```

4. Create a file called `main.py` and paste in the code below **exactly as it is**. Don't fix anything yet!

   ```python
   from fastapi import FastAPI, HTTPException
   from pydantic import BaseModel

   app = FastAPI()


   class book(BaseModel):
       title: str
       author: str
       year: int


   books = []


   @app.get("/books")
   def list_books():
       return books


   @app.post("/books")
   def addBook(new_book: book):
       books.append(new_book)
       print(books)
       return new_book


   @app.get("/books/{index}")
   def get_book(index: int):
       if index < len(books):
           return books[index]
       else:
           return {"message": "not found"}


   @app.delete("/books/{index}")
   def delete_book(index):
       books.pop(index)
       return {"deleted":True}
   ```

5. Commit and push:

   ```bash
   git add main.py
   git commit -m "Add books API"
   git push -u origin feature/books
   ```

6. On GitHub, open a pull request from `feature/books` into `main`. Give it a short description, for example:

   > **What does this PR do?** Adds a simple API for listing, adding, getting and deleting books.
   >
   > **How to test it:** Run `fastapi dev main.py`, open http://127.0.0.1:8000/docs and try each endpoint.

7. Under **Reviewers** on the right-hand side, add your partner.

---

## Part B: Review your partner's PR 

1. Open your partner's PR and go to the **Files changed** tab.
2. Read through `main.py` with the **Starter Coding Standards checklist** (Part C of the handout) beside you.
3. Try running the code. Clone your partner's repo and switch to their branch (the code isn't on `main` yet):

   ```bash
   git clone https://github.com/<partner-username>/code-review-practice.git partner-review
   cd partner-review
   git switch feature/books
   fastapi dev main.py
   ```

   Open http://127.0.0.1:8000/docs and experiment. Add a couple of books first, then try:
   - Getting a book that doesn't exist (e.g. index `10`)
   - Getting book `-1`
   - Deleting a book

   Does each one do what you'd expect? What status code comes back?

4. Leave comments. To comment on a line, hover over it and click the blue **+**. Then click **Start a review** (not *Add single comment*), so all your comments are sent together.

### Your review must include at least:

- [ ] One `praise:` comment: something done well
- [ ] Two `issue:` comments: things that must be fixed
- [ ] One `question:` or `nit:` comment
- [ ] One **suggested change** (see below)
- [ ] A finished review: click **Finish your review**, write a one-line summary and choose **Request changes**

### Reminder: comment labels

| Label | Use it for |
|---|---|
| `issue:` | Something is wrong and must be fixed |
| `suggestion:` | An idea to improve it; up to the author |
| `question:` | Something you don't understand |
| `nit:` | A tiny thing, like a naming or spacing rule |
| `praise:` | Something done well |

Good comments are **specific**, explain **why**, and are about **the code, not the person**. For example:

> **issue:** If the book doesn't exist, this returns a message with status 200, so the client thinks it worked. Could we `raise HTTPException(status_code=404, detail="Book not found")` instead?

### How to make a suggested change

In the comment box, click the **±** icon (*Add a suggestion*). GitHub copies the line into a `suggestion` block. Edit it to show the fixed code:

````markdown
**nit:** Functions should be snake_case (Starter Coding Standards A6):

```suggestion
def add_book(new_book: Book):
```
````

---

## Part C: Respond and merge

1. Open your own PR. Read every comment your partner left.
2. **Reply to every comment.** Either fix it ("Done ✅") or politely explain why not.
3. Accept at least one suggested change by clicking **Commit suggestion**.
4. Fix the remaining issues on your computer. Pull first, because accepting a suggestion added a commit on GitHub:

   ```bash
   git pull
   # make your fixes in main.py
   git add main.py
   git commit -m "Address review comments"
   git push
   ```

   The PR updates automatically. You don't need to open a new one.

5. Click **Resolve conversation** on each comment you've dealt with.
6. Ask your partner to look again: click the 🔄 icon next to their name under **Reviewers**.
7. Your partner checks the changes and chooses **Approve**.
8. Click **Merge pull request**. 🎉

---

## Reflect 

Discuss with your partner:

- What was the most important problem you found? Was it a style issue or a real bug?
- Which comment you **received** was the most useful? Why?
- Was there anything you'd phrase differently next time you review?

---

## Stretch task 

Make reviews compulsory on your repo:

1. Go to **Settings → Branches** (or **Settings → Rules → Rulesets**) and add a rule for `main`.
2. Tick **Require a pull request before merging** and **Require approvals** (1).
3. Try pushing a change straight to `main`. What happens?
