# Micro:bit Iteration (Event Loop)

## What is a Loop?

A **loop** is used to repeat code.

A common loop in MicroPython is:

```python
while True:
```

This means:

* Run the code forever
* The program keeps repeating until stopped

***

## Basic Event Loop Example

```python
from microbit import *

while True:
    display.show(Image.HEART)
    sleep(500)
    display.clear()
    sleep(500)
```

**What happens**

* The program shows a heart
* Waits
* Clears the screen
* Repeats forever

```mermaid
flowchart TD
    A([Start]):::term --> B[/Show heart/]:::io
    B --> C[Wait 500 ms]:::proc
    C --> D[/Clear display/]:::io
    D --> E[Wait 500 ms]:::proc
    E --> B
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
```

The arrow goes back up to the top and there is no **End**: the loop never finishes.

***

## How the Loop Works

Step-by-step:

1. The program enters the loop (`while True`)
2. Runs the code inside
3. Goes back to the top
4. Repeats again

This continues forever unless:

* The micro:bit is reset
* Power is removed

***

## Indentation (VERY IMPORTANT)

Python uses **indentation** to define what belongs inside the loop.

**Correct Example**

```python
from microbit import *

while True:
    display.show(Image.HAPPY)
    sleep(1000)
    display.show(Image.SAD)
    sleep(1000)
```

Both images repeat because they are **inside the loop**

***

**Incorrect Example**

```python
from microbit import *

while True:
    display.show(Image.HAPPY)

sleep(1000)
display.show(Image.SAD)
```

**What happens**

* `HAPPY` repeats forever
* `SAD` never runs

```mermaid
flowchart TD
    A([Start]):::term --> B[/Show HAPPY/]:::io
    B --> B
    B -. never reached .-> C[Wait 1 second]:::never
    C -.-> D[/Show SAD/]:::never
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef never fill:#ffebee,stroke:#e53935,stroke-width:2px,color:#b71c1c,stroke-dasharray:5 4
```

The loop arrow goes straight back to `HAPPY`, so the program never gets past the loop to the un-indented lines.

***

## Fix the Indentation

```python
from microbit import *

while True:
    display.show(Image.HAPPY)
    sleep(1000)
    display.show(Image.SAD)
    sleep(1000)
```

***

## Stopping the Loop

An event loop runs forever, but you can stop it by using a command:  *break*

```python
from microbit import *

count = 0

while True:
    count = count + 1
    if count < 10:
        print(count)
    else:
        break
```

!!! note
    In the above code, the loop will stop after counting to 10 because of the `break` statement.

```mermaid
flowchart TD
    A([Start]):::term --> B[Set count to 0]:::proc
    B --> C[Add 1 to count]:::proc
    C --> D{count < 10?}:::dec
    D -- Yes --> E[/Print count/]:::io
    E --> C
    D -- No --> F([break: leave loop]):::term
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef proc fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#0d47a1
    classDef io fill:#ede7f6,stroke:#7e56c2,stroke-width:2px,color:#4527a0
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
```

***

## Combining Loops and Functions

We can call functions inside a loop.

```python
from microbit import *

def flash(times):
    for i in range(times):
        display.show(Image.HEART)
        sleep(200)
        display.clear()
        sleep(200)

while True:
    if button_a.is_pressed():
        flash(3)
```

**What happens?**

* The loop runs forever
* When button A is pressed → function runs

```mermaid
flowchart TD
    A([Start]):::term --> B{Button A pressed?}:::dec
    B -- Yes --> C[[flash 3]]:::sub
    C --> B
    B -- No --> B
    classDef term fill:#e8f5e9,stroke:#43a047,stroke-width:2px,color:#1b5e20
    classDef dec fill:#fff3e0,stroke:#fb8c00,stroke-width:2px,color:#e65100
    classDef sub fill:#e0f2f1,stroke:#009688,stroke-width:2px,color:#004d40
```

***

## Example: Random Behaviour

```python
from microbit import *
import random

def random_delay():
    return random.randint(1, 3)

def show_face(delay):
    display.show(Image.HAPPY)
    sleep(delay * 1000)

while True:
    d = random_delay()
    show_face(d)
```

**What happens?**

* A random number is generated
* The display shows for a random time
* Repeats forever

***

## Summary

Loops allow us to:

* Repeat actions continuously
* Create interactive programs
* Build event-driven systems

**Key Concepts**

* `while True:` → infinite loop
* Indentation → controls what repeats
* Functions → can run inside loops
* Inputs → (e.g. buttons) work well with loops

***

## Practice Ideas (Micro:bit)

1. Create a loop that:
    * Flashes a smiley face continuously

2. Create a program that displays "Hello <your name>"

***
