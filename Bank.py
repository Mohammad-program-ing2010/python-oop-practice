
class BankAccount:
    def __init__(self, owner, balance, account_number):
        self.owner = owner
        self.balance = balance
        self.account_number = account_number

    def show_info(self):
        print("Owner:", self.owner)
        print("Balance:", self.balance)
        print("Account Number:", self.account_number)

    def deposit(self):
        num = int(input("Enter deposit amount: "))

        if num > 0:
            self.balance += num
            print("Deposit successful!")
        else:
            print("Amount must be greater than zero!")

    def withdraw(self):
        ad = int(input("Enter withdrawal amount: "))

        if 0 < ad <= self.balance:
            self.balance -= ad
            print("Withdrawal successful!")
        else:
            print("Invalid amount or insufficient balance!")

    def check_balance(self):
        print("Current balance:", self.balance)


a1 = BankAccount("Mohammad", 24000000, 123456)
a2 = BankAccount("Zahra", 2700000, 45652)

print("\n--- Account 1 ---")
a1.show_info()
a1.deposit()
a1.withdraw()
a1.check_balance()

print("\n--- Account 2 ---")
a2.show_info()
a2.deposit()
a2.withdraw()
a2.check_balance()
