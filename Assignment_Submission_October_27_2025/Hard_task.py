import datetime

class BankAccount:
    def __init__(self, owner, balance=0, interest_rate=0.03):
        self.owner = owner
        self.balance = balance
        self.interest_rate = interest_rate
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append((datetime.datetime.now(), f"Deposited {amount}"))
        print(f"Deposited {amount}, New Balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append((datetime.datetime.now(), f"Withdrew {amount}"))
            print(f"Withdrew {amount}, New Balance: {self.balance}")
        else:
            print("Insufficient funds!")

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        self.transactions.append((datetime.datetime.now(), f"Interest added: {interest}"))
        print(f"Interest applied: {interest}, New Balance: {self.balance}")

    def show_transactions(self):
        for t in self.transactions:
            print(t)

# Example
account = BankAccount("Bob", 1000)
account.deposit(500)
account.apply_interest()
account.withdraw(300)
account.show_transactions()
