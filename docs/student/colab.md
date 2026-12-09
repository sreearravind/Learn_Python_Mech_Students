# Your first calculation in Google Colab

A notebook is a file ending in `.ipynb` containing text cells and code cells. A code cell runs Python; its output appears below it. Our full beginner notebooks are still planned. Start with a new notebook for this onboarding exercise.

## Open and run

1. Open [Google Colab](https://colab.research.google.com/) and sign in to your own Google account if prompted.
2. Choose **New notebook**. To open a downloaded notebook later, use **File → Open notebook → Upload**. A shared notebook may need **Save a copy in Drive** before editing your own copy.
3. Give your notebook a descriptive title, such as `first_units.ipynb`.
4. Type the code below into a code cell. Use its play button or **Shift+Enter** to run it. Wait for the runtime to connect if needed.

```python
length_mm = 250
length_m = length_mm / 1000
print(length_m, "m")
```

Read `0.25 m` below the cell. The number is the output; the lines above it are the instructions. Before changing 250 to 500, write your prediction in a text cell. Run again and compare with 500 / 1000 = 0.5 m. A variable name describes a quantity but does not enforce its units automatically.

## Save and keep your work

Use **File → Save** for your notebook, then **File → Download → Download .ipynb** for a local copy. Keep the downloaded file in a folder you can find. Reopen it and check that your code and explanation are present. Files uploaded into a runtime are separate from the notebook and may disappear when that runtime ends; download needed outputs/data separately.

## Common first difficulties

- `NameError`: check spelling and run the cell defining the variable first.
- `SyntaxError`: inspect quotes and brackets on the reported line.
- Old output: changing a cell does not recalculate it until you run it.
- Restarted session: run cells from top to bottom; do not rely on a variable left from yesterday.
- A disconnected runtime: save the notebook, reconnect and rerun its cells in order.

For later CSV activities, the lesson must explain which data file to upload and how its path is used. Opening this repository's original generic notebook alone will not provide its `src/` and `data/` folders; it is not a one-click beginner Colab lesson. No GPU is needed for these introductory calculations.

On a phone, rotate the screen if code is difficult to read; use a PC/lab for larger multi-file work. Browser controls can vary. Official reference: [Colab FAQ](https://research.google.com/colaboratory/faq.html). This guide was source-reviewed; a signed-in student session has not yet been piloted.
