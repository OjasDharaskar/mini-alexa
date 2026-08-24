import re

def parse_expression(expr_str: str):
    """Parses a string like '12 + 8' into (num1, operator, num2).
    Returns (None, None, None) if parsing fails.
    """
    pattern = r"^\s*(-?\d+(?:\.\d+)?)\s*([\+\-\*\/])\s*(-?\d+(?:\.\d+)?)\s*$"
    match = re.match(pattern, expr_str.strip())
    if match:
        num1_str, op, num2_str = match.groups()
        try:
            num1 = float(num1_str) if '.' in num1_str else int(num1_str)
            num2 = float(num2_str) if '.' in num2_str else int(num2_str)
            return num1, op, num2
        except ValueError:
            return None, None, None
    return None, None, None

def calculate(num1, op, num2) -> str:
    """Performs the arithmetic operation and returns a formatted result or error message."""
    if op == '+':
        res = num1 + num2
    elif op == '-':
        res = num1 - num2
    elif op == '*':
        res = num1 * num2
    elif op == '/':
        if num2 == 0:
            return "I can't divide by zero — try a different number."
        res = num1 / num2
    else:
        return "Unknown operator."

    if isinstance(res, float) and res.is_integer():
        res = int(res)
    return f"The result is {res}"

def handle_calculator(input_text: str) -> str:
    """Handles the calculator intent.
    If the expression is provided, parses and calculates.
    Otherwise, prompts the user to enter one.
    """
    expr = input_text.replace("calculate", "", 1).strip()
    if not expr:
        expr = input("Assistant: Enter the expression you'd like me to calculate (e.g., 12 + 8):\nYou: ").strip()
    
    num1, op, num2 = parse_expression(expr)
    if num1 is None:
        return "I couldn't parse that calculation. Please use format like 'calculate 12 + 8' (using +, -, *, /)."
    return calculate(num1, op, num2)
