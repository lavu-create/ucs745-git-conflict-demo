def calculate(a, b, op):
    if op == "+": return a + b
    elif op == "-": return a - b
    elif op == "*": return a * b
    elif op == "/": return a / b if b != 0 else "Error: Division by zero"
    return None

if __name__ == "__main__":
    print("Simple Calculator v1.2 - Multiplication & Division Ready")
    print("Add:", calculate(10, 5, "+"), "| Multiply:", calculate(10, 5, "*"))
