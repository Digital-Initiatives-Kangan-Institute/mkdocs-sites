# Flowcharts

A **flowchart** is a diagram that shows the logic of a program, meaning the steps it takes and the decisions it makes, using shapes joined by arrows. Flowcharts and [pseudocode](pseudocode.md) do the same job in different ways: pseudocode describes the plan in words, and a flowchart draws it as a picture. This page covers the standard flowchart symbols, the three building blocks of every program, and a step-by-step recipe for drawing your own.

---

## Why Use a Flowchart?

- You can **see** the path through a program, including every branch and loop.
- Mistakes such as a decision with no "No" path or a loop that never ends are easy to spot.
- They are easy to share. Anyone can follow the arrows, even without knowing any code.
- They work for any programming language, just like pseudocode.

!!! note "Flowchart or pseudocode?"
    Use whichever helps you think. Flowcharts are great for seeing **branches and loops**. Pseudocode is quicker to write and closer to real code. Many programmers sketch a flowchart first, then write the pseudocode, then the Python.

---

## Flowchart Symbols

Every flowchart is built from a small set of shapes. Each shape has a specific meaning, so always use the right one.

![The six main flowchart symbols](../../assets/flowcharts/flowchart-symbols.svg)

| Symbol | Shape | Used for | Pseudocode keywords |
|---|---|---|---|
| Terminator | Rounded rectangle (pill) | Start and End of the program | `BEGIN`, `END` |
| Process | Rectangle | An action or calculation | `SET`, `INCREMENT`, `WAIT` |
| Input / Output | Parallelogram (slanted box) | Getting data in or sending it out | `GET`, `INPUT`, `DISPLAY`, `PRINT` |
| Decision | Diamond | A Yes/No question | `IF`, `WHILE`, `UNTIL` |
| Function call | Rectangle with double sides | Running a function | `CALL` |
| Flow line | Arrow | The order of the steps | (reading order) |

---

## Rules for Drawing Flowcharts

- Every flowchart has exactly one **Start** and at least one **End**.
- Flow goes **top to bottom** (and left to right). Arrows show the direction.
- A **decision** diamond asks a question with a Yes/No (True/False) answer. It always has **two exits**, and both must be **labelled**.
- Every other shape has **one arrow in** and **one arrow out**.
- Keep the text inside each shape short: one action per shape.
- Arrows should never cross if you can avoid it. Move shapes around to keep it tidy.
- Every path must eventually reach an **End**, unless it is a forever loop, which is normal on a micro:bit.

---

## The Three Building Blocks

Every program, no matter how big, is made from just three building blocks: **sequence**, **selection** and **iteration**. Here is what each one looks like as a flowchart and as pseudocode.

### Sequence

Steps run one after another, in order.

```mermaid
flowchart TD
    A([Start]):::term --> B[/Display Hello/]:::io
    B --> C[Wait 1 second]:::proc
    C --> D[/Display happy face/]:::io
    D --> E([End]):::term
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
```

```pseudocode
BEGIN
    DISPLAY "Hello"
    WAIT 1 second
    DISPLAY happy face
END
```

***

### Selection (IF / ELSE)

The program asks a question and takes one of two paths. The paths join back together afterwards.

```mermaid
flowchart TD
    A([Start]):::term --> B[/Get temperature/]:::io
    B --> C{temp > 25?}:::dec
    C -- Yes --> D[/Display Hot/]:::io
    C -- No --> E[/Display Nice/]:::io
    D --> F([End]):::term
    E --> F
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

```pseudocode
BEGIN
    GET temperature
    IF temperature > 25 THEN
        DISPLAY "Hot"
    ELSE
        DISPLAY "Nice"
    END IF
END
```

***

### Selection with more choices (ELSE IF)

For more than two choices, chain decisions together. Each `No` leads to the next question.

```mermaid
flowchart TD
    A([Start]):::term --> B[/Get temperature/]:::io
    B --> C{temp > 25?}:::dec
    C -- Yes --> D[/Display Hot/]:::io
    C -- No --> E{temp below 15?}:::dec
    E -- Yes --> F[/Display Cold/]:::io
    E -- No --> G[/Display Nice/]:::io
    D --> H([End]):::term
    F --> H
    G --> H
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

```pseudocode
IF temperature > 25 THEN
    DISPLAY "Hot"
ELSE IF temperature < 15 THEN
    DISPLAY "Cold"
ELSE
    DISPLAY "Nice"
END IF
```

***

### Iteration (Loops)

A loop is drawn as an arrow that goes **back up** to an earlier step. The decision diamond decides whether to go around again or leave the loop.

**Counting loop (`FOR`):**

```mermaid
flowchart TD
    A([Start]):::term --> B[Set count to 1]:::proc
    B --> C{count 5 or less?}:::dec
    C -- Yes --> D[/Display count/]:::io
    D --> E[Add 1 to count]:::proc
    E --> C
    C -- No --> F([End]):::term
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

```pseudocode
FOR count FROM 1 TO 5
    DISPLAY count
END FOR
```

Notice that a `FOR` loop hides three steps: setting the counter, checking it, and adding 1 to it. A flowchart shows all three.

**Forever loop (the micro:bit event loop):**

Most micro:bit programs run forever. There is no decision to leave the loop, so the arrow simply goes back to the top and the flowchart has no End.

```mermaid
flowchart TD
    A([Start]):::term --> B{Button A pressed?}:::dec
    B -- Yes --> C[/Display happy face/]:::io
    B -- No --> D[/Clear display/]:::io
    C --> B
    D --> B
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

```pseudocode
BEGIN
    LOOP FOREVER
        IF button A is pressed THEN
            DISPLAY happy face
        ELSE
            CLEAR display
        END IF
    END LOOP
END
```

---

## From Pseudocode to Flowchart

Each line of pseudocode maps to one flowchart shape. The colours below show which line becomes which shape.

![Pseudocode lines matched by colour to flowchart shapes](../../assets/flowcharts/pseudocode-to-flowchart.svg)

| Pseudocode | Flowchart shape |
|---|---|
| `BEGIN` / `END` | Terminator (pill) |
| `GET`, `INPUT`, `DISPLAY`, `PRINT` | Input / Output (parallelogram) |
| `SET`, `INCREMENT`, `CALCULATE`, `WAIT` | Process (rectangle) |
| `IF`, `ELSE IF`, `WHILE`, `UNTIL` | Decision (diamond) |
| `ELSE` | The **No** arrow out of a decision |
| `END IF` | The point where the Yes and No paths join |
| `END WHILE`, `END FOR`, `END LOOP` | An arrow looping back up to the decision |
| `CALL` | Function call (double-sided rectangle) |

---

## A Recipe for Drawing Flowcharts

### Step 1: Find the start and end

Draw a **Start** terminator at the top. If the program finishes, draw an **End** at the bottom. If it runs forever, leave the End off.

### Step 2: List the inputs and outputs

What comes in (buttons, sensors) and what goes out (LEDs, sound, serial)? Each of these becomes a **parallelogram**.

### Step 3: Add the steps in order

Draw each action as a **rectangle** (or parallelogram for input/output) and join them with arrows, top to bottom.

### Step 4: Add decisions

Wherever the program asks a question, draw a **diamond**. Write the question so it has a Yes/No answer (e.g. *"Button A pressed?"*), then draw and **label** both exits.

### Step 5: Add loops

If steps repeat, draw an arrow from the end of those steps **back up** to the decision that controls the loop.

### Step 6: Trace it

Put your finger on **Start** and follow the arrows using some example values. Does every path make sense? Does every decision have two labelled exits? Do loops eventually stop (unless they are meant to run forever)?

---

## Worked Examples

### Example: Button counter

**Problem:** Count how many times button A is pressed and show the count. Pressing button B resets it to zero.

```mermaid
flowchart TD
    A([Start]):::term --> B[Set count to 0]:::proc
    B --> C{Button A pressed?}:::dec
    C -- Yes --> D[Add 1 to count]:::proc
    D --> E[/Display count/]:::io
    E --> F{Button B pressed?}:::dec
    C -- No --> F
    F -- Yes --> G[Set count to 0]:::proc
    G --> H[/Display count/]:::io
    H --> C
    F -- No --> C
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

Compare this with the same example on the [pseudocode](pseudocode.md) page. The arrows going back to *Button A pressed?* are the `LOOP FOREVER`.

***

### Example: Thermometer alert

**Problem:** Every 2 seconds, read the temperature. Show an up arrow if it's above 25°C, a down arrow if it's below 15°C, otherwise show a tick.

```mermaid
flowchart TD
    A([Start]):::term --> B[/Get temperature/]:::io
    B --> C{temp > 25?}:::dec
    C -- Yes --> D[/Display up arrow/]:::io
    C -- No --> E{temp below 15?}:::dec
    E -- Yes --> F[/Display down arrow/]:::io
    E -- No --> G[/Display tick/]:::io
    D --> H[Wait 2 seconds]:::proc
    F --> H
    G --> H
    H --> B
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

***

### Example: Using a function

**Problem:** Scroll each name in a list across the display. The work of showing one name is done by a function.

A function gets its **own small flowchart**, which starts with the function's name instead of *Start*. The main flowchart uses the double-sided **function call** shape to run it.

```mermaid
flowchart TD
    subgraph Main program
        A([Start]):::term --> B[Set names to Ana, Ben, Chi]:::proc
        B --> C{More names?}:::dec
        C -- Yes --> D[[show_name next name]]:::sub
        D --> C
        C -- No --> E([End]):::term
    end
    subgraph Function
        F([show_name]):::term --> G[/Display name/]:::io
        G --> H[Wait 500 ms]:::proc
        H --> I([Return]):::term
    end
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
    classDef sub fill:#e0f2f1,stroke:#009688,stroke-width:2px,color:#004d40
```

---

## Common Mistakes

| Mistake | Why it's a problem | Fix |
|---|---|---|
| Decision with only one exit | The program doesn't know what to do for the other answer | Always draw both a **Yes** and a **No** arrow |
| Unlabelled decision arrows | The reader can't tell which path is which | Label every exit from a diamond |
| Question that isn't Yes/No | e.g. *"Temperature?"* has no Yes/No answer | Ask *"Temperature > 25?"* instead |
| Wrong shape | A rectangle used for `DISPLAY` hides that it's an output | Use the parallelogram for input/output |
| Too much text in one shape | Hard to read, and usually hides several steps | One action per shape |
| Loop with no way out | The program never finishes when it should | Make sure the loop's decision can eventually change |

---

## Summary

- A flowchart is a picture of a program's logic, made of shapes joined by arrows.
- Use the right shape: **pill** for Start/End, **rectangle** for processes, **parallelogram** for input/output, **diamond** for decisions, **double-sided rectangle** for function calls.
- Every program is built from **sequence**, **selection** and **iteration**.
- Decisions ask Yes/No questions and always have two labelled exits. Loops are arrows that go back up.
- Each pseudocode line maps to one flowchart shape, so you can turn one into the other.
- Follow the recipe: start and end → inputs and outputs → steps → decisions → loops → trace.
