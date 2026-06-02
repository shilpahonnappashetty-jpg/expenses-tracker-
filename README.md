# Expense Tracker in Python

A simple console-based Expense Tracker built with Python. This project helps users add expenses, view expense history, calculate total spending, and generate category-wise summaries using CSV file storage.

## Features

- Add new expenses
- View all expenses
- Search expenses by category
- Show total spending
- Show category-wise summary
- Delete an expense by ID
- Save data in a CSV file

## Project Structure

```text
expense-tracker-python/
|-- data/
|   `-- expenses.csv
|-- src/
|   `-- expense_tracker.py
|-- .gitignore
|-- README.md
|-- PROJECT_OUTPUT.md
`-- sample_output.txt
```

## Requirements

- Python 3.8 or above

No external packages are required.

## How to Run

Open a terminal inside the project folder and run:

```bash
python src/expense_tracker.py
```

On some systems, use:

```bash
python3 src/expense_tracker.py
```

## Sample Menu

```text
========== Expense Tracker ==========
1. Add Expense
2. View All Expenses
3. Search by Category
4. View Total Spending
5. View Category Summary
6. Delete Expense
7. Exit
Choose an option:
```

## Concepts Used

- Functions
- Lists and dictionaries
- File handling
- CSV module
- Loops and conditions
- Menu-driven programming

## Future Improvements

- Add monthly reports
- Add income tracking
- Add charts
- Add login system
- Add SQLite database support

