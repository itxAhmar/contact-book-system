# Contact Book System

A simple desktop contact manager built with Python 3 and Tkinter. Add, update, delete and search your contacts — all stored locally in SQLite.

## Features

- Add, update and delete contacts (name, phone, email, address)
- Live search by name or phone — results filter as you type
- Contacts stored in a local SQLite database (`contacts.db`, created automatically)
- Clean dark-themed Tkinter interface

## How to Run

Requires Python 3 — no extra packages needed (Tkinter and SQLite are part of the standard library).

```bash
python main.py
```

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Starts the app |
| `ui.py` | Tkinter GUI (`ContactApp` class) |
| `database.py` | SQLite database (`Database` class) |
| `models.py` | Contact model (`Contact` class, OOP) |

## Screenshot

Run `python main.py` to see the app in action.
