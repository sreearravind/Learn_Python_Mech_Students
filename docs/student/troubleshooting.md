# Read an error without guessing

Read the last line of the traceback first, then locate the reported line in your code. Change one cause at a time and rerun. Save a small failing example when asking for help; exclude personal information and credentials.

| Message or symptom | Likely cause | Small correction |
|---|---|---|
| `NameError: name 'length_m' is not defined` | Misspelling or definition cell not run | Use the same name; run the defining line first |
| `SyntaxError` | Missing quote, bracket or invalid expression | Compare pairs of quotes/brackets and the previous line |
| `IndentationError` | Inconsistent leading spaces | Align statements; use consistent spaces in a block |
| `TypeError` when combining text and numbers | Input/text is used as a number | At Level 1, convert numerical text using `float(...)` |
| `ValueError` during conversion | Text such as `ten` cannot become a number | Enter `10`; introduce exception handling at Level 2 |
| `ZeroDivisionError` | Denominator is zero | Check the input and physical domain before dividing |
| `FileNotFoundError` | Wrong directory or missing file | Check filename, folder and current working location |
| `ModuleNotFoundError` in a later-level example | Package or repository files missing | Follow that example's setup; the first unit task needs no packages |
| Correct-looking code, wrong magnitude | Unit mismatch or wrong operator | Compare with a hand calculation and inspect `**` versus `^` |
| Notebook result seems stale | Cell edited but not rerun | Run cells in order and compare outputs |

## Debugging practice

If `length_mm = 250` but the next line uses `length_mms / 1000`, identify the spelling mismatch before running it. Explain why dividing by 1000 is appropriate. If you instead multiply by 1000, Python may run successfully while the engineering result is wrong.

For help, describe the intended calculation, smallest relevant code, exact error, units and what you tried. Do not solve an unfamiliar error by pasting a large replacement program you cannot explain.
