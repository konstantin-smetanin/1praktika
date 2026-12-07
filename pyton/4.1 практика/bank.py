class Account:
    def __init__(self, number, owner, balance=0):
        if balance < 0:
            raise ValueError("Остаток не может быть отрицательным")
        self.number = number
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        self.balance -= amount
    def __repr__(self):
        return f"Account({self.number!r}, {self.owner!r}, {self.balance})"
class SavingsAccount(Account):
    """Сберегательный счёт: начисляет проценты на остаток."""
    def __init__(self, number, owner, balance=0, rate=0.05):
        super().__init__(number, owner, balance)
        self.rate = rate
    def add_interest(self):
        self.balance += self.balance * self.rate
    def __repr__(self):
        return f"SavingsAccount({self.number!r}, {self.owner!r}, {self.balance}, {self.rate})"
class CheckingAccount(Account):
    def __init__(self, number, owner, balance=0, overdraft=0):
        super().__init__(number, owner, balance)
        self.overdraft = overdraft
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if self.balance - amount < -self.overdraft:
            raise ValueError("Превышен овердрафт")
        self.balance -= amount
    def __repr__(self):
        return f"CheckingAccount({self.number!r}, {self.owner!r}, {self.balance}, {self.overdraft})"
