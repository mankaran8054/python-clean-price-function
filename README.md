# python-clean-price-function
A beginner-friendly Python function that converts messy price strings into clean float values using string manipulation and a guard clause.

# Python Clean Price Function

A beginner-friendly Python project that converts messy price strings into clean floating-point numbers.

## Features

- Converts price strings into float values.
- Uses a guard clause to handle invalid input.
- Removes unwanted characters from the price.
- Supports decimal prices.
- Includes simple examples for learning.

## Example Inputs

```python
"Rs. 499"
"$12.50"
"FREE"
"1,299.00"
""
```

## Example Output

```
Original Price -> Cleaned Price

Rs. 499    -> 499.0
$12.50     -> 12.5
FREE       -> 0.0
1,299.00   -> 1299.0
           -> 0.0
```

## Concepts Used

- Python Functions
- Type Hints
- Docstrings
- Guard Clauses
- String Manipulation
- Loops
- Conditional Statements
- `float()`
- `isdigit()`
- `strip()`
- `any()`

## Project Structure

```
python-clean-price-function/
│
├── clean_price.py
└── README.md
```

## Purpose

This project was created as a Python practice exercise to understand how functions work, how to clean text data, and how guard clauses improve code readability.

## Author

Mankaran Singh
