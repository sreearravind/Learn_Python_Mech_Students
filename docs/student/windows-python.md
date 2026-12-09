# Your first calculation on Windows

Use a college-managed Python installation if one is already available; ask the lab instructor before changing it. The first calculation uses only built-in Python. Windows walkthrough testing is pending; the initial tested calculation baseline is Python 3.12 on Linux.

## Install or identify Python

Use the official [Python downloads](https://www.python.org/downloads/) and [Windows instructions](https://docs.python.org/3/using/windows.html). The current official route is the Python install manager. After installing it, reopen Command Prompt and use `py list` to inspect runtimes. With that manager, `py install 3.12` selects the foundation's Python family. Verify it with `py -3.12 --version`.

Older PCs may have the legacy Python launcher, where `py install` is not supported. Do not mix installation methods blindly; ask the lab instructor or follow the official troubleshooting page. If using a traditional installer, ensure IDLE is included; its PATH option makes command discovery easier. Never download a random “Python repair” tool.

## Understand a file and a folder

A folder groups your work. A file contains saved information. Create a folder named `PyMech` in Documents. Python source files end in `.py`; notebooks end in `.ipynb`. Enable file-name extensions in File Explorer so `first_units.py.txt` does not look like a Python file.

## Use an editor first

Launch IDLE for Python 3.12 if installed, or run `py -3.12 -m idlelib` from Command Prompt. In IDLE choose **File → New File**. Type:

```python
length_mm = 250
length_m = length_mm / 1000
print(length_m, "m")
```

Save as `first_units.py` in your PyMech folder. Choose **Run → Run Module** (F5). The shell should display `0.25 m`. Do not type the shell's `>>>` prompt into your file. Predict the result for 500 mm, edit the input, save and run again. Hand-check by dividing by 1000.

## Run a saved file from Command Prompt

Open Command Prompt in the folder containing the file: open that folder in File Explorer, type `cmd` in its address bar and press Enter. Then run:

```bat
py -3.12 first_units.py
```

If the filename contains spaces, put it in double quotes. Keep a copy of your file; output on the screen is not the saved program.

## Common setup problems

| Symptom | First check |
|---|---|
| `py` is not recognised | Reopen the terminal after installation; consult the official manager/launcher troubleshooting guide |
| Python 3.12 cannot be found | Inspect installed runtimes and select/install the intended version with the instructor |
| Cannot open file | Confirm the folder and exact `.py` filename |
| A Store window opens unexpectedly | Check the Windows Python aliases using official troubleshooting instructions |
| Editor runs a different Python | Select the intended interpreter and check its displayed version |
| Window closes immediately | Run from IDLE or an already-open Command Prompt |
| PowerShell activation is blocked later | Use the environment's Python executable directly; do not weaken execution policy for the first lesson |

## Optional VS Code

Install VS Code and Microsoft's Python extension if permitted. Open your PyMech folder, use **Python: Select Interpreter** to select Python 3.12, then open and run your `.py` file. VS Code is an editor, not the Python interpreter. See the [official tutorial](https://code.visualstudio.com/docs/python/python-tutorial).

Scientific packages, virtual environments and notebook servers are contributor/later-level topics. They are not required to complete this first calculation.
