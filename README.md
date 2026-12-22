# Python Programming Practice

This repository contains Python practice programs and examples created while learning Python fundamentals.

## Topics Covered

- **Strings**
  - String data type
  - Positive and negative indexing
  - String slicing
- **Conditional Statements**
  - `if` statement
  - `if-else` statement
  - `if-elif-else` statement
- **Flow Control**
  - Conditional execution
  - `for` loop examples
  - Separating values based on conditions
  - Pass and fail student lists

## Project Files

| File | Description |
|---|---|
| `strex.py` | Examples of strings, indexing, and slicing |
| `conditionalsr.py` | Notes and examples of conditional statements and flow control |
| `if_else.py` | Practice file for `if-else` statements |
| `if_elif_else.py` | Practice file for `if-elif-else` statements |

## Requirements

- Python 3.x
- Any code editor, such as Visual Studio Code
- Python installed on your computer

## How to Run

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run a Python file using:

```bash
python strex.py
```

To run another file, replace `strex.py` with its filename. For example:

```bash
python conditionalsr.py
```

## Example

The `conditionalsr.py` file includes an example that separates student marks into pass and fail lists using a condition:

```python
mark = [35, 80, 22, 67, 90, 28, 45, 76, 15, 55]
pass_list = []
fail_list = []

for marks in mark:
    if marks >= 35:
        pass_list.append(marks)
    else:
        fail_list.append(marks)

print("Pass list:", pass_list)
print("Fail list:", fail_list)
```

## Learning Goal

The goal of this repository is to practice Python basics through small examples and gradually improve programming and problem-solving skills.

---

**Language:** Python
