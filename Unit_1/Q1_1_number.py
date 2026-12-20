# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def prime_factors(n):
    factors, d = [], 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors


def armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)


def palindrome(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


while True:
    print("\n--- Number Suite ---")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome")
    print("3. GCD / LCM")
    print("4. Numeric pyramid")
    print("5. Future option (coming soon)")
    print("0. Exit")
    choice = input("Enter choice: ").strip()
    if choice not in ("0", "1", "2", "3", "4", "5"):
        print("Invalid choice! Try again.")
        continue                      # re-prompt on invalid choice
    if choice == "0":
        print("Goodbye!")
        break                         # exit
    if choice == "5":
        pass                          # placeholder for future option
    elif choice == "1":
        try:
            n = int(input("Enter a positive integer (>1): "))
            if n < 2:
                print("Number must be at least 2.")
                continue
            f = prime_factors(n)
            print("Prime factors:", f)
            print("Prime" if len(f) == 1 else "Not prime")
        except ValueError:
            print("Please enter a valid integer.")
    elif choice == "2":
        try:
            n = int(input("Enter a non-negative integer: "))
            print("Armstrong:", "Yes" if armstrong(n) else "No")
            print("Palindrome:", "Yes" if palindrome(n) else "No")
        except ValueError:
            print("Please enter a valid integer.")
    elif choice == "3":
        try:
            a = int(input("First number: "))
            b = int(input("Second number: "))
            g = gcd(a, b)
            print("GCD =", g)
            print("LCM =", abs(a * b) // g if g else 0)
        except ValueError:
            print("Please enter valid integers.")
    elif choice == "4":
        try:
            pyramid(int(input("Number of rows: ")))
        except ValueError:
            print("Please enter a valid integer.")
