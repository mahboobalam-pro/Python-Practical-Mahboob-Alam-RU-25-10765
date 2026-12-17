# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, owner, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number
        self.owner = owner
        self.__balance = float(opening_balance)
        self.transaction_history = [("Opening balance", self.__balance)]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.transaction_history.append(("Deposit", amount))

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Insufficient balance; overdraft denied.")
        self.__balance -= amount
        self.transaction_history.append(("Withdrawal", amount))

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transaction_history.append((f"Transfer to {other._account_number}", amount))
        other.transaction_history.append((f"Transfer from {self._account_number}", amount))

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

accounts = {}

def find_account():
    number = input("Account number: ").strip()
    if number not in accounts:
        print("Account not found.")
        return None
    return accounts[number]

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.History 7.Update interest 8.Total accounts 0.Exit")
    choice = input("Choose: ").strip()
    try:
        if choice == "1":
            number = input("New 6-12 digit account number: ").strip()
            owner = input("Owner name: ")
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        elif choice == "2":
            account = find_account()
            if account:
                account.deposit(float(input("Amount: ")))
                print("Deposit successful.")
        elif choice == "3":
            account = find_account()
            if account:
                account.withdraw(float(input("Amount: ")))
                print("Withdrawal successful.")
        elif choice == "4":
            sender = find_account()
            receiver = find_account() if sender else None
            if sender and receiver:
                sender.transfer(receiver, float(input("Amount: ")))
                print("Transfer successful.")
        elif choice == "5":
            account = find_account()
            if account: print("Balance:", account.get_balance())
        elif choice == "6":
            account = find_account()
            if account: print("Transaction history:", account.transaction_history)
        elif choice == "7":
            BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
            print("Updated interest rate:", BankAccount.interest_rate)
        elif choice == "8":
            print("Total accounts created:", BankAccount.total_accounts)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
