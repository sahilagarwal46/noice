#!/usr/bin/env python3
"""
Basic Simple Calculator
Supports addition, subtraction, multiplication, and division
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculate(num1, operator, num2):
    """
    Perform calculation based on operator
    
    Args:
        num1: First number
        operator: Operation to perform (+, -, *, /)
        num2: Second number
        
    Returns:
        Result of the calculation
    """
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }
    
    if operator not in operations:
        raise ValueError(f"Invalid operator: {operator}. Use +, -, *, or /")
    
    return operations[operator](num1, num2)

def main():
    """Main function to run the calculator"""
    print("=" * 40)
    print("Basic Simple Calculator")
    print("=" * 40)
    print("Operations: +, -, *, /")
    print("Type 'quit' or 'exit' to exit")
    print("=" * 40)
    
    while True:
        try:
            # Get user input
            user_input = input("\nEnter calculation (e.g., 5 + 3): ").strip()
            
            # Check for exit command
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Thank you for using the calculator. Goodbye!")
                break
            
            # Parse input
            parts = user_input.split()
            
            if len(parts) != 3:
                print("Error: Please enter in format: number operator number")
                print("Example: 5 + 3")
                continue
            
            # Convert to appropriate types
            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])
            
            # Perform calculation
            result = calculate(num1, operator, num2)
            
            # Display result
            print(f"Result: {num1} {operator} {num2} = {result}")
            
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
