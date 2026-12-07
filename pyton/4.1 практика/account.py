class Account:
    def __init__(self, num, own, bal):
        if bal <= 0:
            raise ValueError("начальный остаток не равен 0")
        self.num=num
        self.own=own
        self.bal=bal
    def num(self):
        "номер счета токлько для чтения"
        return self.num
    def own(self):
        "владелец счета только для чтения"
        return self.own
    def bal(self):
        "баланс доступен только для чтения"
        return self.bal
    def dep(self, amount):
        "положить деньги"
        if amount <= 0:
            raise ValueError("cумма должна быть положительной")
        self.bal+=amount
    def withdr(self, amount):
        try:
            "снять деньги"
            if amount <=0:
                raise ValueError("сумма снятия должна быть положительной")
            if amount > self.bal:
                raise ValueError("недостаточно средств")
            self.bal-=amount
        except Valuerror:
            pass
    def __repr__(self):
        return f"account({self.num}, {self.own}, {self.bal})"
"""
acc = Account("40817", "Иван", 1000)
acc.dep(500)
print(acc.bal)          # 1500
acc.withdr(200)#
print(acc.bal)         # 1300
acc.withdr(5000)   # ValueError: недостаточно средств
print(acc.bal)         # 1300 - неудачная операция ничего не испортила
print(acc)                # Account('40817', 'Иван', 1300)
"""
