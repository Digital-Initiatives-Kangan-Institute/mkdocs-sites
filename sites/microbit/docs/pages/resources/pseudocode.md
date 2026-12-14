# Pseudocode

Before you write any Python for your micro:bit, it helps to plan **what** your program should do in plain language. This plan is called **pseudocode**. This page explains what pseudocode is, the common keywords used to write it, and gives you a step-by-step recipe for writing your own.

---

## What is Pseudocode?

**Pseudocode** ("pseudo" means *fake* or *pretend*) is a way of describing the steps of a program using structured English instead of a real programming language.

- It is written for **people**, not computers. It cannot be run.
- It ignores the fussy rules of a language (no colons, brackets, imports or exact function names).
- It focuses on the **logic**: what happens, in what order, and under what conditions.
- It can be turned into *any* programming language later — Python, JavaScript, C#, and so on.

Think of pseudocode like a recipe. A recipe says "beat the eggs" — it doesn't tell you the brand of whisk. In the same way, pseudocode says `DISPLAY "Hello"` — it doesn't care whether that becomes `display.scroll("Hello")` or `print("Hello")`.

![Pseudocode is the bridge between the problem and the Python code](../../assets/pseudocode/pseudocode-bridge.svg)

### Why bother?

| Without pseudocode | With pseudocode |
|---|---|
| You think about the problem *and* the Python syntax at the same time | You solve the problem first, then translate it |
| Bugs in your logic are hidden among syntax errors | Logic mistakes are easy to spot in plain English |
| Hard to explain your plan to a teammate or teacher | Anyone can read it, even non-programmers |

---

## Common Pseudocode Keywords

There is no single "official" pseudocode standard, but most people use the same set of **UPPERCASE keywords**. Writing keywords in capitals makes the structure of your plan stand out from the details.

### Input and Output

| Keyword | Meaning | Example |
|---|---|---|
| `DISPLAY` | Show something to the user (screen, LEDs) | `DISPLAY "Hello"` |
| `PRINT` / `OUTPUT` | Send text out (console, serial monitor) | `PRINT temperature` |
| `INPUT` / `GET` | Receive a value from the user or a sensor | `GET temperature FROM sensor` |
| `READ` | Read a value from a file or sensor | `READ line FROM file` |
| `WRITE` | Save a value to a file | `WRITE score TO file` |

!!! note "DISPLAY vs PRINT"
    Many teachers treat these as the same. On the micro:bit it helps to use `DISPLAY` for the LED grid and `PRINT` for the serial console, so you know which one to use when you translate to Python.

### Storing and Changing Values

| Keyword | Meaning | Example |
|---|---|---|
| `SET` | Give a variable a value | `SET score TO 0` |
| `←` or `=` | Assignment (short form of SET) | `score ← 0` |
| `INCREMENT` / `ADD` | Increase a value | `INCREMENT score BY 1` |
| `DECREMENT` / `SUBTRACT` | Decrease a value | `DECREMENT lives BY 1` |
| `CALCULATE` / `COMPUTE` | Work something out | `CALCULATE average AS total / count` |

### Making Decisions (Selection)

| Keyword | Meaning |
|---|---|
| `IF ... THEN` | Do something only when a condition is true |
| `ELSE IF` | Check another condition if the first was false |
| `ELSE` | Do this when none of the conditions were true |
| `END IF` | Marks the end of the decision |

```pseudocode
IF temperature > 25 THEN
    DISPLAY "Hot"
ELSE IF temperature < 15 THEN
    DISPLAY "Cold"
ELSE
    DISPLAY "Nice"
END IF
```

### Repeating Things (Loops)

| Keyword | Meaning |
|---|---|
| `WHILE ... DO` / `END WHILE` | Repeat while a condition is true |
| `REPEAT ... UNTIL` | Repeat until a condition becomes true (runs at least once) |
| `FOR ... FROM ... TO` / `END FOR` | Repeat a set number of times |
| `FOR EACH ... IN` / `END FOR` | Repeat once for every item in a list |
| `FOREVER` / `LOOP FOREVER` | Repeat with no end (the micro:bit event loop) |

```pseudocode
FOR count FROM 1 TO 5
    DISPLAY count
    WAIT 1 second
END FOR
```

### Functions and Program Structure

| Keyword | Meaning | Example |
|---|---|---|
| `BEGIN` / `END` | Start and end of the program | `BEGIN` ... `END` |
| `FUNCTION` / `END FUNCTION` | Define a reusable block of steps | `FUNCTION show_smile()` |
| `CALL` | Run a function | `CALL show_smile()` |
| `RETURN` | Send a value back from a function | `RETURN total` |
| `WAIT` / `PAUSE` | Stop for a time | `WAIT 500 milliseconds` |

### Comparisons and Logic

Use the same comparisons you'd use in maths, plus the words `AND`, `OR` and `NOT`:

```pseudocode
IF button A is pressed AND button B is pressed THEN
    DISPLAY "Both!"
END IF
```

---

## A Recipe for Writing Pseudocode

Follow these steps every time you need to plan a program.

![The six steps of the pseudocode recipe](../../assets/pseudocode/pseudocode-recipe.svg)

### Step 1: Understand the problem

Write one sentence that describes what the program must do. Identify:

- **Inputs** — what information comes in? (buttons, sensors, user typing)
- **Processing** — what needs to be worked out or decided?
- **Outputs** — what should the user see, hear or get?

![Input, processing and output on the micro:bit](../../assets/pseudocode/input-process-output.svg)

### Step 2: List the steps in order

Write each action on its own line, in the order it should happen. Start each line with a verb or keyword (`SET`, `DISPLAY`, `GET`, `IF`...).

### Step 3: Add decisions and loops

Look for words in the problem like *"if"*, *"when"*, *"otherwise"* (selection) and *"repeat"*, *"keep"*, *"every"*, *"until"* (loops). Wrap the right steps in `IF` or `WHILE`/`FOR` blocks.

### Step 4: Indent to show structure

Anything *inside* an `IF`, loop or function is indented. Always close blocks with `END IF`, `END WHILE`, `END FOR` or `END FUNCTION`.

![The parts of a well-laid-out pseudocode block](../../assets/pseudocode/pseudocode-anatomy.svg)

### Step 5: Trace through it

Pretend to be the computer. Pick some example inputs and walk through your pseudocode line by line. Does it produce the right output? Fix it now — it's much easier than fixing Python later.

### Step 6: Translate to code

Turn each line into Python. Usually one line of pseudocode becomes one or two lines of code.

### Golden rules

- One action per line.
- Keywords in **UPPERCASE**, details in normal case.
- Use meaningful variable names (`temperature`, not `t`).
- Be specific enough that someone else could code it, but don't write actual Python.
- Be consistent — if you choose `DISPLAY`, don't switch to `SHOW` halfway through.

---

## Worked Examples

### Example: Hello micro:bit

**Problem:** Show a greeting, then a happy face.

```pseudocode
BEGIN
    DISPLAY "Hello"
    WAIT 1 second
    DISPLAY happy face image
END
```

Translated to Python:

```python
from microbit import *

display.scroll("Hello")
sleep(1000)
display.show(Image.HAPPY)
```

***

### Example: Button counter

**Problem:** Count how many times button A is pressed and show the count. Pressing button B resets it to zero.

```pseudocode
BEGIN
    SET count TO 0
    LOOP FOREVER
        IF button A was pressed THEN
            INCREMENT count BY 1
            DISPLAY count
        END IF
        IF button B was pressed THEN
            SET count TO 0
            DISPLAY count
        END IF
    END LOOP
END
```

Translated to Python:

```python
from microbit import *

count = 0

while True:
    if button_a.was_pressed():
        count += 1
        display.show(count)
    if button_b.was_pressed():
        count = 0
        display.show(count)
```

Notice how `LOOP FOREVER` matches the micro:bit's `while True:` event loop, and each `IF` block becomes an `if` statement.

***

### Example: Thermometer alert

**Problem:** Every 2 seconds, read the temperature. Show an up arrow if it's above 25°C, a down arrow if it's below 15°C, otherwise show a tick. Also print the temperature to the serial console.

```pseudocode
BEGIN
    LOOP FOREVER
        GET temperature FROM temperature sensor
        PRINT temperature
        IF temperature > 25 THEN
            DISPLAY up arrow
        ELSE IF temperature < 15 THEN
            DISPLAY down arrow
        ELSE
            DISPLAY tick
        END IF
        WAIT 2 seconds
    END LOOP
END
```

Translated to Python:

```python
from microbit import *

while True:
    temp = temperature()
    print(temp)
    if temp > 25:
        display.show(Image.ARROW_N)
    elif temp < 15:
        display.show(Image.ARROW_S)
    else:
        display.show(Image.YES)
    sleep(2000)
```

`ELSE IF` becomes `elif`, and `WAIT 2 seconds` becomes `sleep(2000)` because `sleep` uses milliseconds.

***

### Example: Using a function and a list

**Problem:** Store a list of names and scroll each one across the display with a short pause between them.

```pseudocode
FUNCTION show_name(name)
    DISPLAY name
    WAIT 500 milliseconds
END FUNCTION

BEGIN
    SET names TO ["Ana", "Ben", "Chi"]
    FOR EACH name IN names
        CALL show_name(name)
    END FOR
END
```

Translated to Python:

```python
from microbit import *

def show_name(name):
    display.scroll(name)
    sleep(500)

names = ["Ana", "Ben", "Chi"]
for name in names:
    show_name(name)
```

`FUNCTION` becomes `def`, `FOR EACH ... IN` becomes `for ... in`, and `CALL` disappears: in Python you just write the function's name.

***

### Example: Guessing game (REPEAT ... UNTIL)

**Problem:** Pick a random number from 1 to 5. The player presses A to change their guess and B to submit. Keep going until they guess correctly.

```pseudocode
BEGIN
    SET secret TO random number from 1 TO 5
    SET guess TO 1
    SET correct TO FALSE
    REPEAT
        DISPLAY guess
        IF button A was pressed THEN
            INCREMENT guess BY 1
            IF guess > 5 THEN
                SET guess TO 1
            END IF
        END IF
        IF button B was pressed THEN
            IF guess = secret THEN
                DISPLAY "Correct!"
                SET correct TO TRUE
            ELSE
                DISPLAY "Try again"
            END IF
        END IF
    UNTIL correct = TRUE
END
```

Translated to Python:

```python
from microbit import *
import random

secret = random.randint(1, 5)
guess = 1
correct = False

while not correct:
    display.show(guess)
    if button_a.was_pressed():
        guess += 1
        if guess > 5:
            guess = 1
    if button_b.was_pressed():
        if guess == secret:
            display.scroll("Correct!")
            correct = True
        else:
            display.scroll("Try again")
```

!!! note "Python has no REPEAT ... UNTIL"
    Python doesn't have a `REPEAT ... UNTIL` loop, so we use `while not correct:` instead. It keeps looping until `correct` becomes `True`. The `correct` variable (called a **flag**) is set inside the loop when the player wins.

    Also notice that `=` in pseudocode means "is equal to", but in Python a comparison uses `==`.

---

## Good vs Poor Pseudocode

**Too vague** — another person couldn't code this:

```pseudocode
Do the temperature thing
Show something
```

**Too much like code** — this is just Python with the colons removed:

```python
display.scroll(str(temperature()))
if button_a.was_pressed()
```

**Just right** — clear, structured and language-independent:

```pseudocode
GET temperature FROM sensor
DISPLAY temperature
IF button A was pressed THEN
    SET temperature unit TO Fahrenheit
END IF
```

---

## Quick Reference: Pseudocode to micro:bit Python

| Pseudocode | micro:bit Python |
|---|---|
| `DISPLAY "Hi"` | `display.scroll("Hi")` |
| `DISPLAY happy face` | `display.show(Image.HAPPY)` |
| `PRINT value` | `print(value)` |
| `SET x TO 0` | `x = 0` |
| `INCREMENT x BY 1` | `x += 1` |
| `WAIT 1 second` | `sleep(1000)` |
| `GET temperature FROM sensor` | `temp = temperature()` |
| `IF ... THEN ... END IF` | `if ...:` |
| `ELSE IF` | `elif ...:` |
| `LOOP FOREVER` | `while True:` |
| `FOR count FROM 1 TO 5` | `for count in range(1, 6):` |
| `FOR EACH item IN list` | `for item in list:` |
| `FUNCTION name()` | `def name():` |
| `CALL name()` | `name()` |
| `RETURN value` | `return value` |

---

## Summary

- Pseudocode is a plain-English plan of a program's logic, written before coding.
- Use **UPPERCASE keywords** such as `DISPLAY`, `PRINT`, `GET`, `SET`, `IF`, `ELSE`, `WHILE`, `FOR`, `REPEAT UNTIL`, `FUNCTION`, `CALL` and `RETURN`.
- Indent anything inside a decision, loop or function, and close every block with an `END` keyword.
- Follow the recipe: understand the problem → list the steps → add decisions and loops → indent → trace → translate.
- Good pseudocode is specific enough to code from, but not tied to any one language.
