# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    """Encapsulated bank account supporting deposits, overdraft-protected withdrawals, and transfers."""

    total_accounts: int = 0
    interest_rate: float = 4.5  # Annual interest rate in %
    OVERDRAFT_LIMIT: float = 1000.0  # Allowed overdraft protection buffer

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not BankAccount.validate_account_number(account_number):
            raise ValueError(
                "Invalid account number format. Use 'ACC' followed by 4 to 8 digits (e.g., ACC1001)."
            )
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number = account_number          # Protected attribute
        self.holder_name = holder_name
        self.__balance = float(initial_balance)        # Private attribute
        self.transactions: list[str] = []              # Transaction history list

        BankAccount.total_accounts += 1
        self._record_transaction(f"Account opened with balance INR {self.__balance:.2f}")

    def _record_transaction(self, description: str) -> None:
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{stamp}] {description}")

    @property
    def account_number(self) -> str:
        return self._account_number

    def get_balance(self) -> float:
        """Controlled public accessor for private __balance."""
        return self.__balance

    def deposit(self, amount: float, note: str = "Cash Deposit") -> bool:
        if amount <= 0:
            print("  [Error] Deposit amount must be positive.")
            return False
        self.__balance += amount
        self._record_transaction(f"{note}: +INR {amount:.2f} | Balance: INR {self.__balance:.2f}")
        return True

    def withdraw(self, amount: float, note: str = "Cash Withdrawal") -> bool:
        if amount <= 0:
            print("  [Error] Withdrawal amount must be positive.")
            return False
        if self.__balance - amount < -BankAccount.OVERDRAFT_LIMIT:
            print(
                f"  [Denied] Overdraft limit (INR {BankAccount.OVERDRAFT_LIMIT:.2f}) exceeded. "
                f"Current balance: INR {self.__balance:.2f}"
            )
            return False
        self.__balance -= amount
        self._record_transaction(f"{note}: -INR {amount:.2f} | Balance: INR {self.__balance:.2f}")
        return True

    def transfer(self, target_account: "BankAccount", amount: float) -> bool:
        if self._account_number == target_account.account_number:
            print("  [Error] Source and destination accounts must be different.")
            return False
        if self.withdraw(amount, note=f"Transfer to {target_account.account_number}"):
            target_account.deposit(amount, note=f"Transfer from {self._account_number}")
            return True
        return False

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = float(new_rate)

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        """Validate that account number starts with 'ACC' followed by 4-8 digits."""
        acc_no = acc_no.strip()
        return acc_no.startswith("ACC") and 4 <= len(acc_no[3:]) <= 8 and acc_no[3:].isdigit()

    def display_statement(self) -> None:
        print("\n" + "-" * 66)
        print(f"  Account No    : {self._account_number}")
        print(f"  Account Holder: {self.holder_name}")
        print(f"  Balance       : INR {self.__balance:.2f}")
        print(f"  Interest Rate : {BankAccount.interest_rate:.2f}% p.a.")
        print("  Transactions  :")
        for tx in self.transactions:
            print(f"    - {tx}")
        print("-" * 66)


def main() -> None:
    accounts: dict[str, BankAccount] = {}

    print("=" * 64)
    print("        MULTI-ACCOUNT BANKING APPLICATION (Q3.1)")
    print("=" * 64)

    while True:
        print(
            f"\n[Bank Stats: Total Accounts = {BankAccount.total_accounts} | "
            f"Interest Rate = {BankAccount.interest_rate:.2f}%]"
        )
        print("  1. Open New Account")
        print("  2. Deposit Funds")
        print("  3. Withdraw Funds (Overdraft Protected)")
        print("  4. Transfer Between Accounts")
        print("  5. Update Bank Interest Rate (@classmethod)")
        print("  6. Validate Account Number (@staticmethod)")
        print("  7. View Account Statement & History")
        print("  8. List All Accounts")
        print("  0. Exit")

        choice = input("Select option (0-8): ").strip()

        if choice == "0":
            print("Closing Banking Application. Goodbye!")
            break
        elif choice == "1":
            acc_no = input("  Enter Account Number (e.g., ACC1001): ").strip().upper()
            if acc_no in accounts:
                print("  [Error] Account number already exists.")
                continue
            holder = input("  Enter Account Holder Name: ").strip()
            try:
                opening = float(input("  Enter Opening Balance (INR): ").strip())
                accounts[acc_no] = BankAccount(acc_no, holder, opening)
                print(f"  [Success] Account {acc_no} created for {holder}.")
            except ValueError as err:
                print(f"  [Error] {err}")

        elif choice == "2":
            acc_no = input("  Enter Account Number: ").strip().upper()
            acct = accounts.get(acc_no)
            if not acct:
                print("  [Error] Account not found.")
                continue
            try:
                amt = float(input("  Enter Deposit Amount (INR): ").strip())
                if acct.deposit(amt):
                    print(f"  [Success] Updated balance: INR {acct.get_balance():.2f}")
            except ValueError:
                print("  [Error] Invalid numeric amount.")

        elif choice == "3":
            acc_no = input("  Enter Account Number: ").strip().upper()
            acct = accounts.get(acc_no)
            if not acct:
                print("  [Error] Account not found.")
                continue
            try:
                amt = float(input("  Enter Withdrawal Amount (INR): ").strip())
                if acct.withdraw(amt):
                    print(f"  [Success] Updated balance: INR {acct.get_balance():.2f}")
            except ValueError:
                print("  [Error] Invalid numeric amount.")

        elif choice == "4":
            src_no = input("  Source Account Number     : ").strip().upper()
            dst_no = input("  Destination Account Number: ").strip().upper()
            if src_no not in accounts or dst_no not in accounts:
                print("  [Error] Both source and destination accounts must exist.")
                continue
            try:
                amt = float(input("  Enter Transfer Amount (INR): ").strip())
                if accounts[src_no].transfer(accounts[dst_no], amt):
                    print(f"  [Success] Transferred INR {amt:.2f} from {src_no} to {dst_no}.")
            except ValueError:
                print("  [Error] Invalid numeric amount.")

        elif choice == "5":
            try:
                rate = float(input("  Enter New Annual Interest Rate (%): ").strip())
                BankAccount.update_interest_rate(rate)
                print(f"  [Success] Bank interest rate updated to {BankAccount.interest_rate:.2f}%.")
            except ValueError as err:
                print(f"  [Error] {err}")

        elif choice == "6":
            candidate = input("  Enter Account Number to Validate: ").strip().upper()
            valid = BankAccount.validate_account_number(candidate)
            print(f"  Validation Result for '{candidate}': {'VALID' if valid else 'INVALID'}")

        elif choice == "7":
            acc_no = input("  Enter Account Number: ").strip().upper()
            acct = accounts.get(acc_no)
            if not acct:
                print("  [Error] Account not found.")
                continue
            acct.display_statement()

        elif choice == "8":
            if not accounts:
                print("  [Notice] No accounts opened yet.")
                continue
            print("\n  --- Active Bank Accounts ---")
            for acc in accounts.values():
                print(
                    f"  {acc.account_number:<10} | {acc.holder_name:<20} | "
                    f"Balance: INR {acc.get_balance():>10.2f}"
                )
        else:
            print("  [Invalid] Choose an option from 0 to 8.")


if __name__ == "__main__":
    main()
