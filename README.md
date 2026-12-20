# Interactive CLI Calculator with Persistent CRUD History

A beginner Python command-line calculator built as a hands-on learning project. It features letter-by-letter text animations, input error checks, chained calculations, and local `.txt` file storage to save, view, and delete past calculation history.

## Features

* **Math Operations:** Supports addition (`+`), subtraction (`-`), multiplication (`*`), division (`/`), floor division (`//`), exponents (`**`), and modulus (`%`).
* **Typewriter Text Animation:** Custom `tprint()` and `tinput()` functions print prompts and answers one letter at a time using Python's `time` module.
* **Input Error Handling:** Uses `while` loops and `try/except` blocks to catch invalid numbers, unknown operators, and divide-by-zero errors without crashing.
* **Chained Calculations:** Lets you carry the previous answer directly into the next equation as the first number.
* **Persistent History (Save, View, Delete):**
  * Tracks all valid equations from your current session and skips empty sessions.
  * Asks if you want to save the session with a timestamp into `calhistory.txt`.
  * Lets you read numbered lines from `calhistory.txt` and delete any specific line.

## Requirements

* **Python 3.10 or newer** (required for `match`/`case` statements).
* Uses only built-in Python libraries (`time`), so no extra packages need to be installed.

## How to Run

1. Download or clone this repository.
2. Open your terminal or command prompt in the project folder.
3. Run the script:

```bash
python Interactive_CLI_Calculator_with_Persistent_CRUD_History.py
```

*(Note: `calhistory.txt` is created automatically in the same folder the first time you choose to save a session.)*
