class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Введите положительную сумму")
    def withdraw(self, amount):
        if amount <= self._balance and amount > 0:
            self._balance -= amount
        else:
            print("Недостаточно средств")
    @property
    def balance(self):
        return self._balance
    @balance.setter
    def balance(self, value):
        if value >= 0:
            self._balance = value
        else:
            print("Баланс не может быть отрицательным")
    def transfer (self, other_account, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            other_account._balance += amount
        elif amount <= 0:
            print("Сумма должна быть положительной")
        else:
            print("Недостаточно средств")
den = BankAccount("den", 100)
den.deposit(100)
den.withdraw(55)
slava = BankAccount("slava", 100)
den.transfer(slava, 100)
print(slava.balance)
print(den.__dict__)
print(den.balance)
print("изучаю гит")