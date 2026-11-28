class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance        # private (two underscores)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Not enough money!")
        else:
            self.__balance -= amount

    @property
    def balance(self):                  # read-only access
        return self.__balance

acc = BankAccount("Ali", 100)
acc.deposit(50)
acc.withdraw(500)
acc.withdraw(30)
print(acc.owner, "has", acc.balance)
