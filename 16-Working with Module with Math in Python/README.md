# Working with Modules in Python

## What Are Modules?

Modules are files that group related functions into a single cohesive unit. Instead of scattering functions throughout a codebase, you organize them by purpose: arithmetic operations, login functionality, e-commerce activities, and so on. This supports modular programming, making code easier to maintain, reuse, and understand.

Python ships with many built-in modules. Some functions, like `print()` and `int()`, are always available. Others, like `sqrt()` and `ceil()`, live inside specialized modules such as `math` and must be imported explicitly. This design keeps the core namespace clean while allowing advanced functionality to be loaded on demand.

## Importing the Math Module

There are several ways to import and use module functions.

**Import the whole module:**
```python
import math
print(math.sqrt(16))   # 4.0
print(math.ceil(4.2))  # 5
```

Every function call must be prefixed with the module name. This makes the origin of each function clear but can become verbose.

**Import specific functions:**
```python
from math import sqrt, ceil
print(sqrt(16))  # 4.0
print(ceil(4.2)) # 5
```

This shortens calls but risks naming conflicts with your own functions or other modules.

**Alias the module:**
```python
import math as m
print(m.sqrt(16))  # 4.0
```

Aliasing is useful when module names are long or referenced repeatedly. It balances brevity with clarity.

## Exploring Documentation with help()

Python's built-in `help()` function provides documentation directly in the interpreter, without external resources.

```python
help(math)        # overview of the module
help(math.sqrt)   # details on a specific function
```

This encourages self-learning and reduces dependence on outside references while coding.

## Key Functions Demonstrated

**sqrt(x)** returns the square root of x.

**ceil(x)** always rounds a number up to the nearest integer, unlike normal rounding. For example, `ceil(4.2)` returns `5`. This precise, mathematically defined behavior is common in algorithms and shows why specialized functions matter.

**pow(x, y)** raises x to the power of y, offering an alternative to the `**` operator.

The `math` module contains many more functions than these examples. Experimentation, IDE autocompletion, and `help()` are the best ways to discover them.
