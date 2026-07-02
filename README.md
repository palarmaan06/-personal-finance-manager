# Personal Finance Management System

A command-line Python application that helps you track monthly income,
expenses, and savings using the **50/30/20 budgeting rule** (Needs / Wants /
Savings). Built as a learning project to practice Object-Oriented
Programming (OOP), file persistence, and input validation in Python.

## Features

- **Income tracking** — salary, freelancing, or other extra income sources
- **Credit card analysis** — utilization %, CIBIL score banding, interest
  and total payable calculation
- **Loan/EMI calculator** — standard EMI formula, or manual entry of
  existing loans
- **Expense breakdown** — groceries (scaled by household size), LPG
  cylinder, rent/housing cost, electricity, water
- **Subscription tracking** — Netflix, Spotify, etc., with running total
- **50/30/20 health check** — compares your actual spending against the
  recommended Needs/Wants/Savings percentages and flags where you're over
  or under
- **Persistent history** — every month's summary is saved to
  `finance_history.json`, so you can track trends over time and see whether
  your savings percentage is improving or declining month to month
- **Input validation** — every numeric input is checked; invalid entries
  (typos, blank input, negative numbers where they don't make sense) are
  caught and re-prompted instead of crashing the program

## How to run

Requires **Python 3.7+** (uses only the standard library — no external
packages needed).

```bash
python finance_manager.py
```

You'll see a menu:
```
===== PERSONAL FINANCE MANAGEMENT SYSTEM =====
1. Enter this month's finance data
2. View past saved records
3. Exit
```

Choose `1` to walk through entering a new month's data, or `2` to view
everything you've saved so far.

## Project structure

```
.
├── finance_manager.py        # main program
├── finance_history.json      # auto-generated after your first run (not committed)
└── README.md
```

## Concepts practiced

- Classes and objects (`user_details`, `CreditCard`, `ExtraIncome`,
  `BasicSpending`, `loans`, `Subscriptions`, `OverAllCalculations`)
- Passing objects between classes (dependency injection) so one class can
  read data collected by another
- File I/O and data persistence with `json`
- Exception handling (`try/except`) for both user input and file operations
- String formatting or f-strings for clean CLI output

## Known limitations / possible future improvements

This was built as a learning project, so a few things are intentionally
left as-is for now rather than over-engineered:
- Input collection currently happens inside some class constructors rather
  than being fully separated from calculation logic
- The credit card bank/card menus repeat similar code per bank — could be
  refactored into a data-driven structure (dictionary of banks → cards)
- No graphical interface — this is a terminal-only tool

## Author

Built by [Your Name] as a personal project while studying BCA
(Bachelor of Computer Applications).
