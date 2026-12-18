# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Custom exception raised when attempting square root of a negative number."""
    pass


def perform_operation(op_choice: str) -> tuple[str, float]:
    """Execute the requested mathematical operation and return (expression, result)."""
    if op_choice in {"1", "2", "3", "4", "5"}:
        a = float(input("  Enter first operand (a) : ").strip())
        b = float(input("  Enter second operand (b): ").strip())

        if op_choice == "1":
            return f"{a} + {b}", a + b
        elif op_choice == "2":
            return f"{a} - {b}", a - b
        elif op_choice == "3":
            return f"{a} * {b}", a * b
        elif op_choice == "4":
            if b == 0.0:
                raise ZeroDivisionError("Division by zero is undefined.")
            return f"{a} / {b}", a / b
        elif op_choice == "5":
            return f"pow({a}, {b})", math.pow(a, b)

    elif op_choice == "6":
        x = float(input("  Enter value (x): ").strip())
        if x < 0:
            raise NegativeSqrtError(f"Cannot compute real square root of negative value ({x}).")
        return f"sqrt({x})", math.sqrt(x)

    elif op_choice == "7":
        x = float(input("  Enter positive argument (x): ").strip())
        base_raw = input("  Enter logarithm base (press Enter for natural log e): ").strip()
        if base_raw == "":
            return f"ln({x})", math.log(x)
        base = float(base_raw)
        if base == 1.0:
            raise ZeroDivisionError("Logarithm base 1 causes division by zero.")
        return f"log_{base}({x})", math.log(x, base)

    elif op_choice == "8":
        func_name = input("  Select trig function (sin / cos / tan): ").strip().lower()
        angle_deg = float(input("  Enter angle in degrees: ").strip())
        radians = math.radians(angle_deg)
        if func_name == "sin":
            return f"sin({angle_deg} deg)", math.sin(radians)
        elif func_name == "cos":
            return f"cos({angle_deg} deg)", math.cos(radians)
        elif func_name == "tan":
            return f"tan({angle_deg} deg)", math.tan(radians)
        else:
            raise ValueError(f"Unsupported trigonometric function '{func_name}'.")

    raise ValueError(f"Unknown calculator operation code '{op_choice}'.")


def display_history(history: list[dict]) -> None:
    """Display the in-memory dictionary/list log of valid calculations."""
    if not history:
        print("  [History] No valid calculations recorded yet.")
        return
    print("\n  --- Calculation History Log ---")
    for entry in history:
        print(f"  #{entry['id']:02d} | {entry['expression']:<24} = {entry['result']:.6g}")


def main() -> None:
    history: list[dict] = []
    attempt_counter = 0

    print("=" * 60)
    print("   FAULT-TOLERANT SCIENTIFIC CALCULATOR & LOGGER (Q2.3)")
    print("=" * 60)

    while True:
        print("\nOperations:")
        print("  1. Addition (+)        2. Subtraction (-)     3. Multiplication (*)")
        print("  4. Division (/)        5. Power (a^b)         6. Square Root (sqrt)")
        print("  7. Logarithm (log)     8. Trigonometry        9. View History")
        print("  0. Exit")

        choice = input("Choose operation (0-9): ").strip()
        if choice == "0":
            print(f"Exiting calculator. Total valid calculations logged: {len(history)}")
            break
        if choice == "9":
            display_history(history)
            continue

        attempt_counter += 1
        audit_status = "UNKNOWN"

        try:
            expression, result = perform_operation(choice)
        except NegativeSqrtError as err:
            audit_status = "REJECTED_NEGATIVE_SQRT"
            print(f"  [NegativeSqrtError] {err}")
        except ZeroDivisionError as err:
            audit_status = "REJECTED_ZERO_DIVISION"
            print(f"  [ZeroDivisionError] {err}")
        except OverflowError as err:
            audit_status = "REJECTED_OVERFLOW"
            print(f"  [OverflowError] Numeric result exceeded floating-point limits: {err}")
        except ValueError as err:
            audit_status = "REJECTED_VALUE_ERROR"
            print(f"  [ValueError] Invalid input or domain error: {err}")
        else:
            audit_status = "SUCCESS_LOGGED"
            record = {
                "id": len(history) + 1,
                "expression": expression,
                "result": result,
            }
            history.append(record)
            print(f"  [Result] {expression} = {result:.6g}")
        finally:
            print(
                f"  [Audit] Attempt #{attempt_counter} | Status: {audit_status} "
                f"| Logged History Size: {len(history)}"
            )


if __name__ == "__main__":
    main()
