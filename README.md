# Contact Book System

> **Canonical repository.** This is the maintained Contact Book implementation.
> The older placeholder repository
> [ContactBookSystem](https://github.com/itxAhmar/ContactBookSystem) contains
> no application source — use this repository.

A simple desktop contact manager built with Python 3 and Tkinter. Add, update,
delete and search contacts — all stored locally in SQLite.

## Features

- Add, update and delete contacts (name, phone, email, address)
- Live search by name or phone — results filter as you type
- Contacts stored in a local SQLite database (`contacts.db`, created automatically)
- Clean dark-themed Tkinter interface
- Parameterised SQL queries throughout the database layer

## Architecture

| File | Purpose |
| --- | --- |
| `main.py` | Starts the app |
| `ui.py` | Tkinter GUI (`ContactApp` class) |
| `database.py` | SQLite database (`Database` class; `db_path` is configurable for tests) |
| `models.py` | Contact model (`Contact` class, OOP) |

## Setup and run

Requires Python 3.10+ — no extra packages (Tkinter and SQLite are standard
library; on some Linux distributions Tkinter is a separate system package).

**Windows**

```powershell
py main.py
```

**Apple / macOS**

```bash
python3 main.py
```

**Linux**

```bash
python3 main.py   # if Tkinter is missing: sudo apt install python3-tk
```

## Tests

```bash
python -m unittest discover -s tests -v
```

Covers add/search/update/delete, parameterised-search safety and contact
validation. The Tkinter UI is not exercised headlessly.

## Status

Educational desktop project. Contacts are stored unencrypted in a local
SQLite file — do not store sensitive data in it.
