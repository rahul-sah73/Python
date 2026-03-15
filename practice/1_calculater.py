while True:
    a = input("Enter first number : ").strip()
    op = input("Operator (+ - * / % **): ").strip()
    b = input("Enter second number: ").strip()
    try:
        x = float(a)
        y = float(b)
        if op == "+": res = x + y
        elif op == "-": res = x - y
        elif op == "*": res = x * y
        elif op == "/":
            res = x / y
        elif op == "%": res = x % y
        elif op == "**": res = x ** y
        print("Result:", res)
    except ZeroDivisionError:
        print("Error: Division by zero")
    except ValueError:
        print("Error: Enter valid numbers")
    except Exception as e:
        print(e)

