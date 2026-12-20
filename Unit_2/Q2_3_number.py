# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


print("Operations: + - * / pow sqrt log sin cos tan (angles in degrees) | 'history' | 'quit'")
while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(f"{i}. {h['op']}({h['inputs']}) = {h['result']}")
        continue
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if op in ("+", "-", "*", "/", "pow") else None
        result = calculate(op, a, b)
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Error: division by zero")
    except OverflowError:
        print("Error: result too large")
    except NegativeSqrtError as e:
        print("Custom error:", e)
    else:
        print("Result =", result)
        history.append({"op": op, "inputs": (a, b) if b is not None else (a,), "result": result})
    finally:
        print(f"[Audit] Calculations stored: {len(history)}")
