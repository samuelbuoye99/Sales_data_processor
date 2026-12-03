# Sales Processing System

## 📌 Project Overview

This project is a simple Python sales processing system that demonstrates the use of **functional programming** concepts to process and manipulate sales data.

It uses Python's built-in higher-order functions, including `map()`, `filter()`, and `reduce()`, to calculate sales totals, identify expensive sales, calculate the grand total, and apply discounts without modifying the original data.

## 🚀 Features

The project provides four main functions:

### 1. Line Totals
- Calculates the total value of each sale.
- Multiplies the item's price by its quantity.
- Uses `map()` to process the sales records.

### 2. Expensive Sales
- Filters sales based on a specified minimum total.
- Returns only sales whose total value meets or exceeds the given amount.
- Uses `filter()` to select matching records.

### 3. Grand Total
- Calculates the total value of all sales.
- Uses `reduce()` to combine individual sales totals into one value.

### 4. Apply Discount
- Applies a discount function to each item's price.
- Returns a new list containing the discounted prices.
- Uses `map()` and a lambda function.
- Preserves the original sales list without modification.

## 🛠️ Technologies Used

- **Python 3**
- `map()` – Transforms sales records.
- `filter()` – Selects sales based on conditions.
- `reduce()` – Combines values into a single result.
- `lambda` – Creates small anonymous functions.
- `functools.reduce` – Provides the reduce function.

## 📂 Project Structure

```text
sales-processing/
│
├── main.py
└── README.md
```

## ▶️ How to Run

1. Make sure Python 3 is installed.
2. Clone or download this repository.
3. Open the project directory in your terminal.
4. Run the program:

```bash
python3 main.py
```

## 🧪 Testing

The project includes assertions to verify that each function produces the expected result.

Example:

```python
assert line_totals(sales) == [20.0, 20.0, 40.0]

assert grand_total(sales) == 80.0
```

The tests also verify that applying discounts does not modify the original sales data.

If all assertions pass, the program completes without raising an error.

## 📊 Sample Sales Data

```python
sales = [
    {"item": "Pen", "price": 2.0, "qty": 10},
    {"item": "Notebook", "price": 5.0, "qty": 4},
    {"item": "Bag", "price": 20.0, "qty": 2},
]
```

## 📈 Expected Results

| Operation | Expected Result |
|---|---|
| Line Totals | `[20.0, 20.0, 40.0]` |
| Expensive Sales (25) | Bag |
| Grand Total | `80.0` |
| Discount | 10% off each item |

## 🎯 Learning Objectives

Through this project, I practised:

- Understanding functional programming in Python.
- Working with higher-order functions.
- Using `map()`, `filter()`, and `reduce()`.
- Writing lambda expressions.
- Passing functions as arguments.
- Processing lists of dictionaries.
- Avoiding unnecessary modification of original data.

## 📝 Conclusion

This project demonstrates how Python's functional programming tools can make data processing more concise, reusable, and organised. It also provides practical experience with higher-order functions and function composition.