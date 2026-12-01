"""A simple command-line calculator with type hints and error handling."""
from typing import Callable

Operation = Callable[[float, float], float]


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

OPERATIONS: dict[str, Operation] = {"+": add, "-": subtract, "*": multiply, "/": divide, "^": power}


def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator '{op}'. Use one of: {', '.join(OPERATIONS)}")
    return OPERATIONS[op](a, b)


def parse_number(text: str) -> float:
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a valid number.") from None


def main() -> None:
    print("Simple calculator. Type 'q' to quit.")
    while True:
        expr = input("Enter calculation (e.g. 3 + 4): ").strip()
        if expr.lower() == "q":
            break
        parts = expr.split()
        if len(parts) != 3:
            print("Please use the format: number operator number")
            continue
        try:
            a, b = parse_number(parts[0]), parse_number(parts[2])
            print(f"= {calculate(a, parts[1], b)}")
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
