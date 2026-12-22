# Interactive CLI Calculator with Persistent CRUD History

A beginner Python command-line calculator built as a hands-on learning project. It features letter-by-letter text animations, input validation, chained calculations, and local `.txt` file storage to save, view, and delete past calculations.

## Features

* **Math Operations:** Supports addition (`+`), subtraction (`-`), multiplication (`*`), division (`/`), floor division (`//`), exponents (`**`), and modulus (`%`).
* **Typewriter Text Animation:** Custom `tprint()` and `tinput()` functions print prompts and answers one letter at a time using Python's `time` module.
* **Input & Error Handling:** Uses `while` loops, `try/except`, and `math.isfinite()` to catch invalid inputs, non-finite floats (`nan`, `inf`, `-inf`), unknown operators, divide-by-zero errors, and exponentiation `OverflowError` (such as `10 ** 1000`) without crashing.
* **Chained Calculations:** Lets you carry the previous answer directly into the next calculation as the first number.
* **Persistent History (Save, View, Delete):**
  * Tracks all valid calculations from your current session and skips empty sessions.
  * Saves each session with a timestamp header into `calhistory.txt`.
  * Displays blank lines and session headers without numbers, numbers only calculation records (`1, 2, 3...`), and maps each deletion choice to the exact record while leaving session headers intact (also handles files with headers only).

## Requirements

* **Python 3.10 or newer** (required for `match`/`case` statements).
* Uses only built-in Python standard library modules (`math`, `time`) — no extra packages needed.

## How to Run

1. Download or clone this repository.
2. Open your terminal or command prompt in the project folder.
3. Run the script:

```bash
python calculator.py
```

*(Note: `calhistory.txt` is created automatically in the same folder the first time you choose to save a session.)*

## Recent Fixes (Post-Testing)

Following independent manual functional and input testing, the calculator was updated to:

* Reject non-finite floating-point inputs (`nan`, `inf`, `-inf`, and case variants) via `math.isfinite()`.
* Catch `OverflowError` during exponentiation and continue cleanly instead of crashing.
* Replace raw line-number deletion with indexed calculation-only deletion so blank lines and session headers cannot be accidentally deleted.

## Known Limitations

* `0 ** -1` raises an unhandled `ZeroDivisionError`.
* Computed outputs are not re-validated with `math.isfinite()`, so very large multiplications/additions (e.g., `1e308 * 10`) can produce `inf`, and `1e308 // 1e-10` raises an unhandled `OverflowError` when cast to `int`.
* Raising a negative number to a fractional exponent (e.g., `(-2) ** 0.5`) produces a complex number, which raises `TypeError` if reused with `//` or `%`.
* Deleting every calculation under a session leaves its empty `---` session header behind in `calhistory.txt`.
