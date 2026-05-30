# Modules In Python

A structured study guide covering Python modules — what they are, how to import them, and how namespaces work. Each section maps directly to the corresponding lesson in the Python Essentials curriculum.

---

## Contents

| Section | Topic |
|---------|-------|
| 1.1.1 | What is a Module? |
| 1.1.2 | How to Make Use of a Module? |
| 1.1.3 | Importing a Module |
| 1.1.4 | Namespace |
| 1.1.5 | Importing a Module: Continued |
| 1.1.6 | Importing a Module: `*` |
| 1.1.7 | The `as` Keyword |
| 1.1.8 | Aliasing |
| 1.1.9 | Section Summary |
| 1.1.10 | Section Quiz |

---

## 1.1.1 — What is a Module?

As programs grow they become harder to manage. A **module** is a self-contained Python file that handles one specific task and can be plugged into a larger program.

Splitting a big problem into smaller, manageable pieces is called **decomposition**. Modules are how Python does it.

| Without Modules | With Modules |
|-----------------|--------------|
| One giant, messy file | Many small, focused files |
| Hard to find bugs | Bugs are easier to isolate |
| Developers clash over the same code | Each developer owns their piece |
| Hard to grow or maintain | The project can scale easily |

---

## 1.1.2 — How to Make Use of a Module?

A module is a **file** containing Python definitions and statements that can be imported and used when needed.

You can relate to a module in two ways:

- **As a user** — you import and use an existing module.
- **As a supplier** — you create a module for others to use.

Every module has a **name**. Python ships with hundreds of ready-made modules — together they form the **Python Standard Library**.

> Full reference: https://docs.python.org/3/library/index.html

A module can contain: functions, variables, constants, classes, and objects.

---

## 1.1.3 — Importing a Module

Use the `import` keyword to load a module before using it.

```python
import math          # single module (preferred)

import math          # multiple modules — one per line (preferred)
import sys

import math, sys     # multiple modules — one line (valid but not recommended)
```

> `import` is a **keyword** — it cannot be used as a variable name.
> Place imports **before** the first use; best practice is at the top of the file.

---

## 1.1.4 — Namespace

A **namespace** is a container where names live. Every name inside a namespace must be unique.

When you `import math`, its names (`sin`, `pi`, etc.) stay inside **math's namespace** — they do not enter yours. This prevents collisions between your code and library code.

### The LEGB Rule

Python searches namespaces in this order, stopping at the first match:

| Letter | Namespace | Where |
|--------|-----------|-------|
| **L** | Local | Inside the current function |
| **E** | Enclosing | An outer function (nested functions) |
| **G** | Global | The main script / module level |
| **B** | Built-in | Python itself (`print`, `len`, etc.) |

---

## 1.1.5 — Importing a Module: Continued

### Method 1 — `import math` (dot notation required)

```python
import math
print(math.sin(math.pi / 2))   # 1.0
```

The module's names stay in its own namespace. You **must** prefix every name with `math.`

### Method 2 — `from math import name`

```python
from math import sin, pi
print(sin(pi / 2))              # 1.0 — no prefix needed
```

Only the listed names enter your namespace. Names brought in this way behave like ordinary variables — redefining them later replaces the imported version. **Order matters**: the last definition wins.

---

## 1.1.6 — Importing a Module: `*`

```python
from math import *
print(sin(pi / 2))   # 1.0
print(e)             # 2.718...
print(floor(3.7))    # 3
```

The `*` imports **everything** from the module into your namespace — no dot needed for any name.

| | |
|---|---|
| **Convenient** | No need to list individual names |
| **Risky** | Any module name silently overwrites yours — no warning |

> Use `*` only for quick scripts and experiments. Avoid it in production code.

### All Three Methods Compared

| Import style | Dot notation? | What enters your namespace? | Safety |
|---|---|---|---|
| `import math` | Required | Nothing | Safest |
| `from math import sin, pi` | Not needed | Only listed names | Safe |
| `from math import *` | Not needed | Everything | Risky |

---

## 1.1.7 — The `as` Keyword

**Aliasing** gives an imported module or entity a different name to use in your code.

```python
import math as m
print(m.sin(m.pi / 2))   # 1.0
# math.pi  →  NameError — original name is gone
```

> `as` is a **keyword** — it cannot be used as a variable name.

Common industry conventions that use aliasing:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Aliasing also works on individual entities:

```python
from math import pi as PI, sin as sine
print(sine(PI / 2))   # 1.0
```

---

## 1.1.8 — Aliasing

| Form | Effect |
|------|--------|
| `import math as m` | Whole module aliased — `math` is gone, use `m` |
| `from math import sin as sine` | Single entity aliased — `sin` is gone, use `sine` |
| `from math import pi as PI, sin as sine, cos as cosine` | Multiple aliases in one line |

In every case the **original name is replaced** — using it after aliasing raises a `NameError`.

---

## 1.1.9 — Section Summary

| # | Import form | Dot needed? | Notes |
|---|---|---|---|
| 1 | `import mod` | Yes | Safest; one per line preferred |
| 2 | `import mod` + `mod.name` | Yes | Access via `mod.entity` |
| 3 | `from mod import name` | No | Only listed names imported |
| 4 | `from mod import *` | No | Everything imported; risky |
| 5 | `from mod import name as alias` | No | Original name inaccessible |

---

## 1.1.10 — Section Quiz

**Q1** — `import mint` → how do you call `make_money()`?
```python
mint.make_money()
```

**Q2** — `from mint import make_money` → how do you call it?
```python
make_money()
```

**Q3** — You already have your own `make_money()`. How do you import mint's version without renaming yours?
```python
from mint import make_money as make_more_money
```

**Q4** — `from mint import *` → how do you call `make_money()`?
```python
make_money()
```

---

## File

| File | Description |
|------|-------------|
| `Modules_In_Python.py` | Full annotated source — all sections with working code examples |
