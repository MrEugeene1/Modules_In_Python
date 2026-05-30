# ============================================================
# 1.1.1 WHAT IS A MODULE?
# ============================================================

# THE PROBLEM: CODE GETS BIG
# --------------------------
# As programs grow, they become harder to manage.
# More features = more lines of code = more complexity.
# Big code is like a giant machine: the bigger it is,
# the harder it is to find what's broken.

# THE TEAM PROBLEM
# ----------------
# When many developers work on the SAME file at the same time,
# things go wrong fast — people overwrite each other's work,
# bugs appear out of nowhere, and progress slows to a crawl.

# THE SOLUTION: DECOMPOSITION (SPLITTING THE WORK)
# -------------------------------------------------
# Think of it like planning a wedding.
# You don't do everything yourself. You hire specialists:
#   - A caterer    → handles food
#   - A photographer → handles photos
#   - A DJ          → handles music
# Each person owns one job. Together, they make it work.

# MODULES WORK THE SAME WAY.
# A module is a separate file that handles ONE specific part
# of your program. For example:
#   - One module → User Interface (buttons, screens, input)
#   - Another    → Logic (calculations, data, results)

# WHY MODULES MATTER
# ------------------
# Without Modules:
#   - One giant, messy file
#   - Hard to find bugs
#   - Developers clash over the same code
#   - Hard to grow or maintain
#
# With Modules:
#   - Many small, focused files
#   - Bugs are easier to isolate
#   - Each developer works on their own piece
#   - The project can scale easily

# KEY TAKEAWAY
# ------------
# A MODULE is a self-contained piece of code, saved in its
# own file, that handles a specific task — and can be plugged
# into a larger program.
#
# Breaking a big problem into smaller, manageable pieces
# is called DECOMPOSITION. Modules are how Python does it.

# ============================================================

# ============================================================
# 1.1.2 HOW TO MAKE USE OF A MODULE?
# ============================================================

# WHAT IS A MODULE? (Official Definition)
# ----------------------------------------
# A module is a FILE containing Python definitions and
# statements that can be imported and used when needed.

# TWO SIDES OF MODULES
# --------------------
# There are two ways you can relate to a module:
#
#   1. AS A USER
#      You use a module that already exists — either one
#      written by someone else, or one you made earlier
#      in a bigger project.
#
#   2. AS A SUPPLIER
#      You CREATE a new module — either for your own use,
#      or to share with other programmers to make their
#      lives easier.
#
# We'll look at both, but one at a time.

# HOW ARE MODULES IDENTIFIED?
# ----------------------------
# Every module has a NAME. To use a module, you need to
# know its name — that's your key to unlocking it.

# THE PYTHON STANDARD LIBRARY
# ----------------------------
# Python comes with a large collection of ready-made modules.
# Think of them as "Python's extra equipment" — tools that
# are already built and waiting for you to use.
#
# Together with Python's built-in functions, these modules
# form the PYTHON STANDARD LIBRARY.
#
# Think of it like a real library:
#   - The LIBRARY  → the standard library as a whole
#   - The SHELVES  → folders that organize the modules
#   - The BOOKS    → individual modules
#   - The CHAPTERS → entities inside each module
#
# Full list of all modules in the standard library:
# https://docs.python.org/3/library/index.html

# WHAT'S INSIDE A MODULE?
# ------------------------
# Each module contains ENTITIES. These can be:
#   - Functions   (reusable blocks of code)
#   - Variables   (stored values)
#   - Constants   (fixed values that don't change)
#   - Classes     (blueprints for creating objects)
#   - Objects     (instances of classes)
#
# Once you know how to access a module, you can use
# ANY of the entities it contains.

# EXAMPLE: THE math MODULE
# -------------------------
# One of the most commonly used modules is called: math
#
# The name says it all — it contains a rich collection
# of mathematical tools, including functions like:
#   - sin()   → calculates the sine of an angle
#   - log()   → calculates the logarithm of a number
#   - and many more...
#
# The math module is a great starting point for learning
# how to import and use modules in Python.

# ============================================================

# ============================================================
# 1.1.3 IMPORTING A MODULE
# ============================================================

# WHAT DOES "IMPORTING" MEAN?
# ----------------------------
# A module is like a book on a shelf.
# Knowing it exists isn't enough — you have to TAKE IT OFF
# THE SHELF before you can use it.
# That act of "taking the book off the shelf" = IMPORTING.

# THE import KEYWORD
# -------------------
# To make a module usable, you use the import instruction:
#
#   import math
#
# This tells Python: "Find the module named math,
# load it, and make its contents available to me."
#
# Note: import is a KEYWORD — just like if, for, while, etc.
# It has special meaning in Python and cannot be used
# as a variable name.

# PLACEMENT RULE
# ---------------
# The import instruction can go ANYWHERE in your code,
# BUT it must come BEFORE you first use anything from the module.
# Best practice: put all imports at the TOP of your file.

# IMPORTING ONE MODULE
# ---------------------
import math   # now math's tools are available to use

# IMPORTING MULTIPLE MODULES — TWO WAYS
# ---------------------------------------

# WAY 1: Separate import statements (PREFERRED)
# Using separate lines is cleaner and easier to read.
# It also makes it simple to comment out or remove one module.
# import math
# import sys

# WAY 2: One import statement, comma-separated list
# import math, sys
# This works too, but is less readable and less maintainable.

# KEY TAKEAWAY
# ------------
# Use import to bring a module's contents into your program.
# Prefer one import per line for clarity.
# Always import before you use — best practice is at the top.

# ============================================================

# ============================================================
# 1.1.4 NAMESPACE
# ============================================================

# WHAT IS A NAMESPACE?
# ---------------------
# A namespace is a space where names (identifiers) live.
# The rule inside any namespace: every name must be UNIQUE.
# Two different objects cannot share the same name in the
# same namespace.
#
# Real-world analogy:
#   Think of a school. In Class A there is a student "John".
#   In Class B there is ALSO a student "John".
#   They share the same name but are different people.
#   Each CLASSROOM is its own namespace — the same name can
#   exist in two classrooms without any confusion.

# WHY NAMESPACES MATTER WITH IMPORTS
# ------------------------------------
# When you do:
#
#   import math
#
# Python loads the math module, BUT its names (like sin, pi)
# do NOT enter YOUR code's namespace.
# They stay inside math's OWN namespace.
#
# This means you can safely have your own variable called pi
# or sin — they will NOT clash with math's pi or math's sin.

pi = 3.14          # YOUR pi — lives in your namespace
# math.pi          # math's pi — lives in math's namespace
# They are completely separate. No conflict.

# HOW TO ACCESS A MODULE'S NAMES
# --------------------------------
# Since math's names live in math's namespace, you must
# QUALIFY them — prefix the name with the module name and a dot:
#
#   math.pi        → the pi that belongs to math
#   math.sin(x)    → the sin function that belongs to math
#
# The dot ( . ) is like saying "go look inside this module".

import math

print(math.pi)          # 3.141592653589793  — math's pi
print(pi)               # 3.14               — YOUR pi
print(math.sin(0))      # 0.0

# THE FOUR NAMESPACES IN PYTHON
# ------------------------------
# Python organises names into 4 nested namespaces.
# Python searches them in this order (the LEGB rule):
#
#   L — Local      (inside the current function)
#   E — Enclosing  (outer function, if nested)
#   G — Global     (the main script / module level)
#   B — Built-in   (Python's own built-ins: print, len, etc.)
#
# Python stops searching as soon as it finds the name.

x = "global"           # G — Global namespace

def outer():
    x = "enclosing"    # E — Enclosing namespace
    def inner():
        x = "local"    # L — Local namespace
        print(x)       # finds "local" first → prints "local"
    inner()
    print(x)           # finds "enclosing" → prints "enclosing"

outer()
print(x)               # finds "global" → prints "global"
print(len("hi"))       # len lives in the B — Built-in namespace

# SUMMARY
# --------
# - A namespace is a container of names; each name is unique
#   within that container.
# - Importing a module does NOT dump its names into your
#   namespace — you must use the dot notation: module.name
# - This design prevents name collisions between your code
#   and library code.
# - Python resolves names using the LEGB order:
#   Local → Enclosing → Global → Built-in

# ============================================================

# ============================================================
# 1.1.5 IMPORTING A MODULE: CONTINUED
# ============================================================

# METHOD 1: import math  (dot notation required)
# ------------------------------------------------
# When you import a module this way, ALL of its contents are
# loaded — but into the MODULE'S namespace, not yours.
# You MUST qualify every name with the module name and a dot.

import math
print(math.sin(math.pi / 2))   # 1.0

# The dot notation anatomy:
#   math . sin
#   ^^^^   ^^^
#   module  entity inside that module
#
# The qualification is COMPULSORY with this import style.
# There is no shortcut — if you write just sin(pi/2) it will
# fail because sin and pi are not in your namespace.

# TWO NAMESPACES COEXISTING
# --------------------------
# Your names and a module's names can have the same spelling
# without interfering. Python always knows which is which
# because they live in separate namespaces.

import math

def sin(x):             # YOUR sin function
    if 2 * x == pi:
        return 0.99999999
    else:
        return None

pi = 3.14               # YOUR pi

print(sin(pi / 2))          # 0.99999999  — YOUR sin, YOUR pi
print(math.sin(math.pi / 2))# 1.0         — math's sin, math's pi

# METHOD 2: from module import entity
# ------------------------------------
# This form selectively pulls ONE or MORE names from a module
# DIRECTLY into your namespace — no dot needed afterwards.
#
# Syntax:
#   from math import pi           # import just pi
#   from math import sin, pi      # import sin AND pi
#
# Effect:
#   - Only the listed names are imported.
#   - Those names are usable WITHOUT qualification.
#   - Everything else in the module is NOT available.
#   - math.e would raise an error — e was not imported.

from math import sin, pi

print(sin(pi / 2))      # 1.0 — no math. prefix needed

# IMPORTANT: "from import" names CAN be overwritten
# --------------------------------------------------
# Once a name is imported into your namespace it behaves like
# any other variable. If you redefine it later, the new
# definition replaces the imported one.

from math import sin, pi

print(sin(pi / 2))      # 1.0  — still using math's versions

pi = 3.14               # redefine pi in your namespace

def sin(x):             # redefine sin in your namespace
    if 2 * x == pi:
        return 0.99999999
    else:
        return None

print(sin(pi / 2))      # 0.99999999 — now using YOUR versions

# ORDER MATTERS
# -------------
# Whichever definition comes LAST wins in your namespace.
# If you import AFTER your own definitions, the import
# overwrites your versions — the reverse is also true.

pi = 3.14

def sin(x):
    if 2 * x == pi:
        return 0.99999999
    else:
        return None

print(sin(pi / 2))      # 0.99999999 — YOUR versions used here

from math import sin, pi    # import now overwrites your definitions

print(sin(pi / 2))      # 1.0 — math's versions restored

# SUMMARY
# --------
# import math          → dot notation required (math.sin, math.pi)
# from math import sin → no dot needed, but only sin is imported
# Names brought in by "from import" live in YOUR namespace and
# can be overwritten by later assignments — order matters.

# ============================================================

# ============================================================
# 1.1.6 IMPORTING A MODULE: *
# ============================================================

# METHOD 3: from module import *
# --------------------------------
# The asterisk ( * ) means "everything".
# This imports ALL entities from the module directly into
# your namespace — no dot notation needed for any of them.

from math import *

print(sin(pi / 2))      # 1.0  — no math. prefix needed
print(e)                # 2.718281828...  — Euler's number
print(floor(3.7))       # 3

# CONVENIENT?  YES.
# ------------------
# You don't have to list every name you need.
# Everything the module provides is immediately available.

# UNSAFE?  ALSO YES.
# -------------------
# The problem: you may not know ALL the names a module defines.
# If any of them match a name you are already using, your
# version is silently overwritten — no warning, no error.
#
# Example of the risk:
#   e = 2.72          # YOUR variable e
#   from math import * # math's e (2.71828...) now overwrites yours
#   print(e)           # prints math's e, not yours — silent bug!

# WHEN TO USE IT
# ---------------
# - Quick scripts and experiments where brevity matters.
# - Interactive sessions / notebooks for convenience.
# - AVOID in production or shared code — name collisions are
#   hard to debug because the overwrite is invisible.

# COMPARISON OF ALL THREE IMPORT METHODS
# ----------------------------------------
#
#   import math
#       All of math is loaded. Dot notation required.
#       Safest — your namespace is never touched.
#
#   from math import sin, pi
#       Only sin and pi are imported into your namespace.
#       No dot needed. Safe if you know what you are importing.
#
#   from math import *
#       EVERYTHING is imported into your namespace.
#       No dot needed. Convenient but risky.

# SUMMARY
# --------
# Use "from math import *" only as a temporary shortcut.
# For real code, prefer explicit imports so it is always
# clear where each name comes from and collisions are avoided.

# ============================================================

# ============================================================
# 1.1.7 THE as KEYWORD
# ============================================================

# WHAT IS ALIASING?
# ------------------
# Aliasing means giving an imported module (or entity) a
# different name — a nickname — to use in your code instead
# of its original name.
#
# Two common reasons to alias:
#   1. The module name clashes with a name you already use.
#   2. The module name is long and you want a shorter version.

# SYNTAX: import module as alias
# --------------------------------
# import module as alias
#
#   module → the real name of the module
#   alias  → the nickname you want to use in your code
#
# After this line, the original name is NO LONGER available —
# only the alias works.

import math as m        # math is now known as m

print(m.pi)             # 3.141592653589793
print(m.sin(m.pi / 2))  # 1.0
# print(math.pi)        # NameError — 'math' is no longer defined

# Note: as is a KEYWORD — just like import, from, def, etc.
# It cannot be used as a variable name.

# PRACTICAL USE: shortening long or common module names
# -------------------------------------------------------
# In data science and scientific computing, aliasing is
# standard convention — you will see these everywhere:
#
#   import numpy as np
#   import pandas as pd
#   import matplotlib.pyplot as plt
#
# These are not required, but they are industry conventions
# that make code shorter and instantly recognisable.

# ALIASING A SPECIFIC ENTITY
# ----------------------------
# The as keyword also works with "from ... import":
#
#   from math import pi as PI
#   from math import sin as sine
#
# This imports the entity under a new name directly into
# your namespace.

from math import pi as PI, sin as sine

print(PI)               # 3.141592653589793
print(sine(PI / 2))     # 1.0
# print(pi)             # NameError — 'pi' was imported as PI
# print(sin(0))         # NameError — 'sin' was imported as sine

# SUMMARY
# --------
# import math as m          → whole module, aliased to m
# from math import pi as PI → single entity, aliased to PI
# The original name becomes unavailable once aliased.
# Use aliasing to avoid name conflicts or shorten long names.

# ============================================================

# ============================================================
# 1.1.8 ALIASING
# ============================================================

# ALIASING THE WHOLE MODULE
# --------------------------
# import math as m  →  "m" is now the only way to reach the module.
# The original name "math" is gone — using it will raise a NameError.

import math as m

print(m.sin(m.pi / 2))   # 1.0
# print(math.sin(...))   # NameError: name 'math' is not defined

# ALIASING A SINGLE ENTITY
# -------------------------
# from module import name as alias
#
# The entity is imported into your namespace under the alias.
# The original name is inaccessible — only the alias exists.

from math import sin as sine

print(sine(m.pi / 2))    # 1.0
# print(sin(m.pi / 2))   # NameError: name 'sin' is not defined

# MULTIPLE ALIASES IN ONE LINE
# -----------------------------
# You can alias several entities at once by separating each
# "name as alias" pair with a comma.
#
#   from module import n as a, m as b, o as c

from math import pi as PI, sin as sine, cos as cosine

print(sine(PI / 2))      # 1.0
print(cosine(0))         # 1.0
print(PI)                # 3.141592653589793

# SUMMARY
# --------
# import math as m                      → module alias
# from math import pi as PI             → entity alias
# from math import pi as PI, sin as sine → multiple entity aliases
# In all cases: the original name is replaced by the alias.
# Using the original name after aliasing will cause a NameError.

# ============================================================

# ============================================================
# 1.1.9 SECTION SUMMARY
# ============================================================

# 1. IMPORTING A MODULE AS A WHOLE
# ---------------------------------
# import mod1
# import mod2
# import mod3
#
# Preferred: one module per line.
# Also valid but not recommended: import mod1, mod2, mod3

# 2. USING ENTITIES FROM A FULLY IMPORTED MODULE
# ------------------------------------------------
# After "import my_module", every entity must be prefixed
# with the module name using dot notation.
#
# import my_module
# result = my_module.my_function(my_module.my_data)
#
# No name from the module enters your namespace — no conflicts.

# 3. IMPORTING SELECTED ENTITIES
# --------------------------------
# from module import my_function, my_data
# result = my_function(my_data)
#
# The listed names enter YOUR namespace — no dot needed.
# Risk: if you have a variable with the same name, it will be
# silently overwritten (or will overwrite the import).

# 4. IMPORTING ALL ENTITIES  ( * )
# ---------------------------------
# from my_module import *
# result = my_function(my_data)
#
# Everything from the module enters your namespace.
# Most convenient, most dangerous — unnamed conflicts can
# occur with any name the module defines.

# 5. ALIASING ON IMPORT
# ----------------------
# from module import my_function as fun, my_data as dat
# result = fun(dat)
#
# The entity is imported under a new name.
# The original name is no longer accessible.
# Solves name conflicts without renaming your own code.

# ============================================================

# ============================================================
# 1.1.10 SECTION QUIZ
# ============================================================

# Q1: Module imported as a whole — how to call make_money()?
# -----------------------------------------------------------
# import mint
#
# Answer: mint.make_money()
# You must qualify the name with the module — dot notation required.

# Q2: Entity imported by name — how to call make_money()?
# --------------------------------------------------------
# from mint import make_money
#
# Answer: make_money()
# The name is now in your namespace — no prefix needed.

# Q3: You already have your own make_money() function.
#     How do you import mint's make_money without renaming yours?
# ---------------------------------------------------------------
# Answer: alias the imported one
#
# from mint import make_money as make_more_money
#
# Your make_money stays untouched.
# mint's version is available as make_more_money.

# Q4: All entities imported with * — how to call make_money()?
# ------------------------------------------------------------
# from mint import *
#
# Answer: make_money()
# Everything from mint is in your namespace — no prefix needed.

# ============================================================
