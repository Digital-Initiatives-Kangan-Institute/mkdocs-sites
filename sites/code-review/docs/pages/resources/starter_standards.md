# Starter Coding Standards: Python & FastAPI

These are our team's starter coding standards. They're short on purpose: just the rules you'll use every day.

- **Part A** covers the essentials of **PEP 8**, the official Python style guide.
- **Part B** adds a few team rules that PEP 8 doesn't cover.
- **Part C** is a checklist to use when you write or review code.

> **The golden rule:** Code is read far more often than it is written. Write for the next person who reads it, which is often you in three months.

---

## Part A: PEP 8 essentials

[PEP 8](https://peps.python.org/pep-0008/) is the official style guide for Python code. Almost every Python team uses it as a starting point, so following it makes your code look familiar to any Python developer.

PEP 8 itself says consistency matters most **within a project**. If the code you're working in already does something a certain way, match it.

### A1. Indentation

Use **4 spaces** per indentation level. Never tabs.

```python
# ✅ Do
def greet(name):
    if name:
        return f"Hello, {name}"
    return "Hello"
```

```python
# ❌ Don't (2 spaces)
def greet(name):
  if name:
    return f"Hello, {name}"
  return "Hello"
```

> **Tip:** Set your editor to insert 4 spaces when you press Tab. VS Code does this for Python by default.

### A2. Line length

Keep lines to a maximum of **79 characters**. To break a long line, wrap it inside brackets rather than using a backslash.

```python
# ✅ Do
total = calculate_total(
    items, discount=0.1, include_tax=True, currency="AUD"
)
```

```python
# ❌ Don't
total = calculate_total(items, discount=0.1, include_tax=True, currency="AUD", rounding=2)
```

### A3. Blank lines

- **Two** blank lines before and after top-level functions and classes
- **One** blank line between methods inside a class
- Use single blank lines inside a function sparingly, to separate logical steps

```python
# ✅ Do
import math


def area(radius):
    return math.pi * radius ** 2


def circumference(radius):
    return 2 * math.pi * radius
```

```python
# ❌ Don't
import math
def area(radius):
    return math.pi * radius ** 2
def circumference(radius):
    return 2 * math.pi * radius
```

### A4. Imports

- Put imports at the **top** of the file
- **One module per line** (but `from x import a, b` is fine)
- Group them in this order, with a blank line between groups:
  1. Standard library (`os`, `json`, `datetime`)
  2. Third-party packages (`fastapi`, `pydantic`)
  3. Your own project's modules
- **Never** use wildcard imports (`from x import *`). They hide where names come from
- Remove imports you don't use

```python
# ✅ Do
import json
import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.models import Item
```

```python
# ❌ Don't
from fastapi import *
import os, json
from app.models import Item
from pydantic import BaseModel
```

### A5. Whitespace

| Rule | ✅ Do | ❌ Don't |
|---|---|---|
| One space around `=` and comparison operators | `x = 1`, `if x == 1:` | `x=1`, `if x==1:` |
| One space after a comma | `add(1, 2)` | `add(1,2)` |
| No space just inside brackets | `add(1, 2)`, `items[0]` | `add( 1, 2 )`, `items[ 0 ]` |
| No space before a comma or colon | `{"name": name}` | `{"name" : name}` |
| No space before a function call's brackets | `print("hi")` | `print ("hi")` |
| No spaces around `=` for keyword arguments and defaults | `def greet(name="World"):` | `def greet(name = "World"):` |
| …**but** use spaces when there's a type hint | `def greet(name: str = "World"):` | `def greet(name: str="World"):` |

### A6. Naming

| What | Style | ✅ Example |
|---|---|---|
| Variables and functions | `snake_case` | `user_name`, `get_user()` |
| Classes | `PascalCase` | `UserCreate`, `ShoppingCart` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_ITEMS = 50` |
| Modules (files) | short, `snake_case` | `models.py`, `user_service.py` |

Also:

- **Never** use `l` (lower-case L), `O` or `I` as single-letter names. They look like `1` and `0`
- **Don't** reuse built-in names like `list`, `dict`, `id`, `input`, `type`, `sum`. You'll break the built-in for the rest of that scope
- **Do** use names that describe what something is: `user_count`, not `x` or `data2`

```python
# ✅ Do
MAX_RETRIES = 3


class OrderItem:
    pass


def calculate_total(prices):
    return sum(prices)
```

```python
# ❌ Don't
maxRetries = 3


class order_item:
    pass


def CalculateTotal(list):
    return sum(list)
```

### A7. Comments and docstrings

- Comments explain **why**, not **what**. The code already says what
- Keep comments up to date. A wrong comment is worse than no comment
- Write comments as complete sentences
- Inline comments: use sparingly, with **two spaces** before the `#` and one after
- Give every public function and class a **docstring** in `"""triple double quotes"""`

```python
# ✅ Do
def apply_discount(price, percent):
    """Return the price after applying a percentage discount."""
    # Round to cents so totals match the payment provider.
    return round(price * (1 - percent / 100), 2)
```

```python
# ❌ Don't
def apply_discount(price, percent):
    # multiply price
    return round(price * (1 - percent / 100), 2) #round it
```

### A8. Comparisons and conditions

| Rule | ✅ Do | ❌ Don't |
|---|---|---|
| Compare to `None` with `is` / `is not` | `if user is None:` | `if user == None:` |
| Don't compare booleans to `True`/`False` | `if is_active:` | `if is_active == True:` |
| Empty lists, strings and dicts are "falsy": use that | `if items:` / `if not items:` | `if len(items) > 0:` |
| Use `is not`, not `not ... is` | `if user is not None:` | `if not user is None:` |
| Put the body of an `if` on its own line | see below | `if not items: return []` |

```python
# ✅ Do
if not items:
    return []
```

### A9. Exceptions

- Catch **specific** exceptions. A bare `except:` catches everything, including typos in your own code and even Ctrl+C
- Keep the code inside `try` as small as possible
- Never silently ignore errors with `pass`

```python
# ✅ Do
try:
    age = int(user_input)
except ValueError:
    print("Please enter a number")
```

```python
# ❌ Don't
try:
    age = int(user_input)
except:
    pass
```

### A10. Return statements

Be consistent. If a function returns a value in some cases, it should **explicitly** return in every case.

```python
# ✅ Do
def find_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None
```

```python
# ❌ Don't
def find_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return user
```

### A11. Quotes

PEP 8 doesn't prefer single or double quotes. It just says pick one and stick with it. **Our team uses double quotes** (`"hello"`).

---

## Part B: Team rules (beyond PEP 8)

### B1. General Python

| Rule | ✅ Do | ❌ Don't |
|---|---|---|
| Add type hints to function parameters and return values | `def add(a: int, b: int) -> int:` | `def add(a, b):` |
| Use f-strings to build strings | `f"Hello, {name}"` | `"Hello, " + name` |
| Keep functions short and doing one thing | `validate_order()`, then `save_order()` | One 80-line `process()` function |
| Remove debugging `print()` calls before committing | | `print("got here")` |
| Delete code instead of commenting it out (Git remembers it) | | `# old_total = calc(x)` |
| **Never** put passwords, API keys or tokens in code | `os.environ["API_KEY"]` | `API_KEY = "abc123"` |

### B2. FastAPI

| Rule | ✅ Do | ❌ Don't |
|---|---|---|
| Paths are lower-case **plural nouns**. The HTTP method is the verb | `GET /items`, `POST /items`, `GET /items/{item_id}` | `GET /getItems`, `POST /addItem` |
| Use a **Pydantic model** for request bodies | `def create_item(item: ItemCreate):` | `def create_item(name, price):` or `item: dict` |
| Report errors with **`HTTPException`** and the right status code | `raise HTTPException(status_code=404, detail="Item not found")` | `return {"error": "not found"}` (this sends a 200 "OK"!) |
| Return **201** when a POST creates something | `@app.post("/items", status_code=201)` | Leaving the default 200 |
| Give every endpoint a **docstring**. It appears in `/docs` | `"""Return all items."""` | *(nothing)* |
| Add **type hints** to path and query parameters, so FastAPI validates them | `def get_item(item_id: int):` | `def get_item(item_id):` |

A small example that follows every rule above:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class ItemCreate(BaseModel):
    name: str
    price: float


class Item(ItemCreate):
    id: int


items: list[Item] = []


@app.get("/items")
def list_items() -> list[Item]:
    """Return all items."""
    return items


@app.post("/items", status_code=201)
def create_item(new_item: ItemCreate) -> Item:
    """Add a new item."""
    item = Item(id=len(items) + 1, **new_item.model_dump())
    items.append(item)
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int) -> Item:
    """Return a single item by its ID."""
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
```

---

## Part C: Quick checklist

Use this before you open a PR, and when you review someone else's.

**Layout**
- [ ] 4-space indentation, lines under 79 characters
- [ ] Two blank lines between top-level functions and classes
- [ ] Imports at the top, grouped, no wildcards, none unused
- [ ] Spacing follows the whitespace rules

**Names**
- [ ] `snake_case` functions and variables, `PascalCase` classes, `UPPER_SNAKE_CASE` constants
- [ ] Names are descriptive; no `l`, `O`, `I`, and no reused built-ins

**Logic**
- [ ] `is None`, not `== None`; no `== True`
- [ ] Specific exceptions only; no bare `except:` or `except: pass`
- [ ] Every path through a function returns something explicitly

**Tidiness**
- [ ] Docstrings on functions, classes and endpoints
- [ ] Type hints on parameters and return values
- [ ] No debug `print()`, commented-out code or secrets

**FastAPI**
- [ ] Plural-noun paths, no verbs
- [ ] Pydantic models for request bodies
- [ ] Errors raised with `HTTPException` and the right status code
- [ ] `status_code=201` on POSTs that create something

---

*These are starter standards. As the team grows, we'll review and add to them together.*
