class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, additions):
        self.balance = self.balance + additions

    def withdraw(self, subtraction):
        if self.balance - subtraction < 0:
            print(f"Not enough money")
        else:
            self.balance = self.balance - subtraction

    def summary(self):
        return f"{self.owner} has ${self.balance}"


account = BankAccount("XY", 100)

account.deposit(50)
account.withdraw(30)
print(account.summary())  

account.withdraw(500)      # Not enough money
print(account.summary())   # XY has $120
account.withdraw(120)
print(account.summary())   # XY has $0