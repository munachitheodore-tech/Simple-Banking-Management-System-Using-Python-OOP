class SavingsAccount:
    def __init__(self, owner, account_no):
        self.owner = owner
        self.account_no = account_no
        self.balance = 0
        self.history = []

    def add_money(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        self.balance += amount
        self.history.append(f"Deposited ₦{amount:.2f}")
        print("Deposit successful.")

    def remove_money(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Insufficient funds.")
            return

        self.balance -= amount
        self.history.append(f"Withdrawn ₦{amount:.2f}")
        print("Withdrawal successful.")

    def display_balance(self):
        print(f"\nCurrent Balance: ₦{self.balance:.2f}")

    def display_history(self):
        print("\n===== TRANSACTION HISTORY =====")

        if not self.history:
            print("No transactions available.")
        else:
            for count, record in enumerate(self.history, start=1):
                print(f"{count}. {record}")

    def account_details(self):
        print("\n===== ACCOUNT DETAILS =====")
        print(f"Account Holder: {self.owner}")
        print(f"Account Number: {self.account_no}")
        print(f"Balance: ₦{self.balance:.2f}")


def main():
    print("===== SIMPLE BANKING SYSTEM =====")

    name = input("Enter Account Holder Name: ")
    acc_no = input("Enter Account Number: ")

    account = SavingsAccount(name, acc_no)

    while True:
        print("\n========== MENU ==========")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. View Account Details")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            account.add_money(amount)

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            account.remove_money(amount)

        elif choice == "3":
            account.display_balance()

        elif choice == "4":
            account.display_history()

        elif choice == "5":
            account.account_details()

        elif choice == "6":
            print("Thank you for using our banking system.")
            break

        else:
            print("Invalid option. Please try again.")


main()
