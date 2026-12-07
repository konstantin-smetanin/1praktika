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
    def __init__(self, number, owner, balance=0, rate=0.05):
        super().__init__(number, owner, balance)
        self.rate = rate
    def add_interest(self):
        self.balance += self.balance * self.rate
    def __repr__(self):
        return (f"SavingsAccount({self.number!r}, {self.owner!r}, "
                f"{self.balance}, {self.rate})")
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
        return (f"CheckingAccount({self.number!r}, {self.owner!r}, "
                f"{self.balance}, {self.overdraft})")
class Customer:
    def __init__(self, name, customer_id):
        self.name = name
        self.customer_id = customer_id
        self._accounts = []          
    def add_account(self, account):
        self._accounts.append(account)
    def remove_account(self, number):
        for i, account in enumerate(self._accounts):
            if account.number == number:
                del self._accounts[i]
                return
        raise KeyError(f"У клиента нет счёта {number}")
    def accounts(self):
        return list(self._accounts)
    def total_balance(self):
        return sum(a.balance for a in self._accounts)
class Bank:
    def __init__(self):
        self._customers = {}                 
        self._accounts = {}             
        self._owner_of = {}                  
    def add_customer(self, customer):
        if customer.customer_id in self._customers:
            raise ValueError(f"Клиент {customer.customer_id} уже есть")
        self._customers[customer.customer_id] = customer
    def customer(self, customer_id):
        if customer_id not in self._customers:
            raise KeyError(f"Клиента {customer_id} нет в банке")
        return self._customers[customer_id]
    def open_account(self, customer_id, account):
        if customer_id not in self._customers:
            raise KeyError(f"Клиента {customer_id} нет в банке")
        if account.number in self._accounts:
            raise ValueError(f"Счёт {account.number} уже открыт")
        self._accounts[account.number] = account
        self._owner_of[account.number] = customer_id
        self._customers[customer_id].add_account(account)
    def close_account(self, number):
        if number not in self._accounts:
            raise KeyError(f"Счёта {number} нет в банке")
        account = self._accounts[number]
        if account.balance != 0:
            raise ValueError("Закрыть можно только счёт с нулевым остатком")
        del self._accounts[number]            
        self._customers[self._owner_of.pop(number)].remove_account(number)
    def _get_account(self, number):
        if number not in self._accounts:
            raise KeyError(f"Счёта {number} нет в банке")
        return self._accounts[number]
    def transfer(self, from_number, to_number, amount):
        if from_number == to_number:
            raise ValueError("Нельзя перевести на тот же счёт")
        src = self._get_account(from_number)
        dst = self._get_account(to_number)
        src.withdraw(amount)      
        dst.deposit(amount)       
    def accounts(self, customer_id, min_balance=None):
        if customer_id not in self._customers:
            raise KeyError(f"Клиента {customer_id} нет в банке")
        result = []
        for account in self._customers[customer_id].accounts():
            if min_balance is None or account.balance >= min_balance:
                result.append(account)
        return result
    def total_deposits(self):
        return sum(a.balance for a in self._accounts.values())
