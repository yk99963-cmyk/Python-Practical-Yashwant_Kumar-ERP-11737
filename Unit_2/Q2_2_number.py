# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0   # global counter


def track():
    global operations
    operations += 1


def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    local_var = "I am local"          # local scope
    return f"{greeting}, {name}{punctuation}"


def read_list():
    return [float(x) for x in input("Enter numbers separated by spaces: ").split()]


while True:
    print("\n1. Recursion  2. Arguments & Scope  3. Lambda/Map/Filter  0. Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            n = int(input("Enter n (0-25): "))
            track()
            print("Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
            print("Factorial:", factorial(n))
            lst = [int(x) for x in input("Enter integers: ").split()]
            print("Recursive sum:", list_sum(lst))
            t = int(input("Search value (binary search on sorted list): "))
            idx = binary_search(sorted(lst), t)
            print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "")
        elif ch == "2":
            track()
            print(greet("Ravi"))
            print(greet("Ravi", "Namaste"))
            print(greet(punctuation="?", name="Asha", greeting="Hi"))
            print("Total operations executed so far (global):", operations)
        elif ch == "3":
            track()
            data = read_list()
            cleaned = list(filter(lambda x: x >= 0, data))
            evens = list(filter(lambda x: x % 2 == 0, cleaned))
            discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
            squared = list(map(lambda x: x ** 2, evens))
            print("Cleaned (no negatives):", cleaned)
            print("Evens:", evens)
            print("10% discounted:", discounted)
            print("Squares of evens:", squared)
        elif ch == "0":
            print("Total operations:", operations)
            break
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input, try again.")
