# Basic Simple Calculator

A simple command-line calculator that performs basic arithmetic operations.

## Features

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Input validation
- Error handling (including division by zero)

## Requirements

- Python 3.x

## Usage

### Running the Calculator

```bash
python3 calculator.py
```

### Using the Calculator

Once started, the calculator will prompt you to enter calculations in the format:

```
number operator number
```

#### Examples:

```
10 + 5      # Addition: Result = 15.0
20 - 8      # Subtraction: Result = 12.0
6 * 7       # Multiplication: Result = 42.0
15 / 3      # Division: Result = 5.0
```

### Exiting

To exit the calculator, type any of the following:
- `quit`
- `exit`
- `q`

## Running Tests

To run the test suite:

```bash
python3 test_calculator.py
```

For verbose test output:

```bash
python3 test_calculator.py -v
```

## Functions

### Core Functions

- `add(a, b)` - Adds two numbers
- `subtract(a, b)` - Subtracts b from a
- `multiply(a, b)` - Multiplies two numbers
- `divide(a, b)` - Divides a by b (raises ValueError if b is 0)
- `calculate(num1, operator, num2)` - Performs calculation based on operator

## Error Handling

The calculator handles various error scenarios:
- Division by zero
- Invalid operators
- Invalid input format
- Non-numeric inputs

## Example Session

```
========================================
Basic Simple Calculator
========================================
Operations: +, -, *, /
Type 'quit' or 'exit' to exit
========================================

Enter calculation (e.g., 5 + 3): 10 + 5
Result: 10.0 + 5.0 = 15.0

Enter calculation (e.g., 5 + 3): 20 - 8
Result: 20.0 - 8.0 = 12.0

Enter calculation (e.g., 5 + 3): quit
Thank you for using the calculator. Goodbye!
```
