def calculate(a, b, op):
    if op == "+": return a + b
    elif op == "-": return a - b
    elif op == "*": return a * b
    return None

if __name__ == "__main__":
    print("Simple Calculator v1.1 - Multiplication Ready")
    print("Result:", calculate(10, 5, "+"))
