# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

def read_positive_int(prompt: str) -> int:
    """Read and validate a positive integer using explicit type casting."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # Explicit type casting
            if value <= 0:
                print("  [Invalid] Please enter a positive integer greater than 0.")
                continue
            return value
        except ValueError:
            print("  [Invalid] Numeric integer input is required.")


def prime_factors_and_check(n: int) -> None:
    """Compute prime factors and check whether n is prime."""
    if n == 1:
        print("  1 is neither prime nor composite. Prime factors: None")
        return

    is_prime = True
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            is_prime = False
            break

    factors = []
    temp = n
    divisor = 2
    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 1
    if temp > 1:
        factors.append(temp)

    status = "Prime" if is_prime else "Composite"
    print(f"  Number: {n} -> {status}")
    print(f"  Prime Factorization: {' x '.join(str(f) for f in factors)}")


def armstrong_and_palindrome(n: int) -> None:
    """Verify whether n is an Armstrong number and/or a Palindrome."""
    num_digits = len(str(n))
    temp = n
    armstrong_sum = 0
    reversed_num = 0

    while temp > 0:
        digit = temp % 10
        armstrong_sum += digit ** num_digits
        reversed_num = (reversed_num * 10) + digit
        temp //= 10

    is_armstrong = (armstrong_sum == n)
    is_palindrome = (reversed_num == n)

    print(f"  Armstrong Check : {'Yes' if is_armstrong else 'No'} (sum of digits^{num_digits} = {armstrong_sum})")
    print(f"  Palindrome Check: {'Yes' if is_palindrome else 'No'} (reversed = {reversed_num})")


def gcd_and_lcm(a: int, b: int) -> None:
    """Compute GCD and LCM of two positive integers using arithmetic operators."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = (a * b) // gcd_val

    print(f"  GCD({a}, {b}) = {gcd_val}")
    print(f"  LCM({a}, {b}) = {lcm_val}")


def numeric_pyramid(rows: int) -> None:
    """Print a centered nested-loop numeric pyramid pattern."""
    print(f"\n  Numeric Pyramid ({rows} rows):")
    for i in range(1, rows + 1):
        print("  " + "  " * (rows - i), end="")
        for asc in range(1, i + 1):
            print(f"{asc} ", end="")
        for desc in range(i - 1, 0, -1):
            print(f"{desc} ", end="")
        print()


def future_modular_exponentiation_feature() -> None:
    """Placeholder reserved for a future number-theory extension."""
    pass


def main() -> None:
    print("=" * 56)
    print("   MENU-DRIVEN NUMBER THEORY & PATTERN SUITE (Q1.1)")
    print("=" * 56)

    while True:
        print("\nSelect an option:")
        print("  1. Prime Factors & Prime Check")
        print("  2. Armstrong & Palindrome Verification")
        print("  3. GCD & LCM Calculation")
        print("  4. Nested-Loop Numeric Pyramid Pattern")
        print("  5. Modular Exponentiation (Coming Soon)")
        print("  6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            n = read_positive_int("Enter a positive integer: ")
            prime_factors_and_check(n)
        elif choice == "2":
            n = read_positive_int("Enter a positive integer: ")
            armstrong_and_palindrome(n)
        elif choice == "3":
            a = read_positive_int("Enter first positive integer : ")
            b = read_positive_int("Enter second positive integer: ")
            gcd_and_lcm(a, b)
        elif choice == "4":
            rows = read_positive_int("Enter number of pyramid rows: ")
            numeric_pyramid(rows)
        elif choice == "5":
            # Explicit pass placeholder for future option as required
            future_modular_exponentiation_feature()
            pass
            print("  [Notice] Option 5 is a placeholder reserved for a future update.")
        elif choice == "6":
            print("Exiting Number Theory Suite. Goodbye!")
            break
        else:
            print("  [Error] Invalid choice. Please select an option from 1 to 6.")
            continue


if __name__ == "__main__":
    main()
