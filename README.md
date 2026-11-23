# Mini Library Manager

A menu-driven command-line program for a small library, written in Python.

## Features

1. **Add a book** (title and author)
2. **Borrow a book:** marks it as borrowed
3. **Return a book:** marks it as available again
4. **View inventory:** lists every book with its author and status
5. **Exit**
6. **Persistent storage:** the library is saved to `library.json` and loaded automatically on startup.

Titles and authors are cleaned up (spaces trimmed, title case) so "the hobbit" and "The Hobbit " are treated as the same book. Borrowing or returning a book that does not exist, or is in the wrong state, gives a clear message instead of an error.

## Run it

```
python library.py
```

Needs Python 3.8 or newer. No packages to install.

## How it works

The library is a dictionary whose keys are book titles and whose values are small dictionaries holding the author and the status. Each menu option is its own function.

## What I learned

Dictionaries of dictionaries, input normalisation, and splitting a program into small functions with a `main()` loop.

## Next steps

- Add tests with `pytest`.

Built by Chloe.
