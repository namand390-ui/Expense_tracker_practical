# Personal Expense Tracker

A simple Python program that takes a list of daily expenses, adds them up, and tells the user which spending category they fall in. It also rejects wrong inputs safely.

Made as part of the **Python for Data, Intelligence and Security (Y1UD102B)** End Semester Skill Examination, B.Tech Cyber Security, Sem I, Galgotias University.

## Features

- Calculates the total of all expenses using `sum()`
- Classifies spending using `if-elif-else`
- Rejects negative expenses with a clear `[REJECTED]` message
- Rejects non-numeric values (like text)
- Rejects an empty expense list

## Spending Categories

| Total Expense (Rs.) | Category |
|---|---|
| Less than 2000 | Low Spending (High Savings) |
| 2000 to 5000 (both included) | Moderate Spending (Balanced) |
| More than 5000 | High Spending (Review Budget) |

## Requirements

- Python 3.8 or above
- No external libraries needed

## How to Run

1. Clone the repository:
   ```
   git clone https://github.com/<your-username>/Personal_Expense_Tracker.git
   cd Personal_Expense_Tracker
   ```
2. Run the program:
   ```
   python expense_tracker.py
   ```

## Sample Output

Input: `[450.0, 1200.0, 850.0]`

```
Total Expense: Rs. 2500.00 | Category: Moderate Spending (Balanced)
```

Input with a negative value: `[500.0, -150.0]`

```
[REJECTED] Invalid negative expense: -150.0
```

## Using the Function in Your Own Code

```python
from expense_tracker import analyze_expenses

result = analyze_expenses([500, 300])
# Prints: Total Expense: Rs. 800.00 | Category: Low Spending (High Savings)
# Returns: (800, 'Low Spending (High Savings)')
```

If the input is invalid, the function returns `None`.

## Test Cases

| Test Case | Input | Expected Result | Status |
|---|---|---|---|
| TC01 | [450, 1200, 850] | Moderate Spending (Balanced) | Pass |
| TC02 | [500, 300] | Low Spending (High Savings) | Pass |
| TC03 | Contains -150.0 | Rejected with error message | Pass |
| TC04 | [2000] | Moderate Spending (Balanced) | Pass |
| TC05 | [5000] | Moderate Spending (Balanced) | Pass |
| TC06 | [5000.01] | High Spending (Review Budget) | Pass |

## Project Structure

```
Personal_Expense_Tracker/
├── expense_tracker.py
└── README.md
```

## Author

- Name: ____________
- Roll No: ____________
- Course: B.Tech Cyber Security, 1st Year
- University: Galgotias University
