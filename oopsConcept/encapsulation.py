class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self._balance=balance
    def deposit(self,amount):
        if amount <=0:
            raise ValueError('Deposit must be greater than Zero')
        self._balance += amount
    def withdraw(self,amount):
        if amount <=0:
            raise ValueError('Deposit must be greater than Zero')
        if amount > self._balance:
            raise ValueError('Withdraw amount more than balance')
        self._balance -= amount
    def get_balance(self):
        return self._balance

account = BankAccount('jhon', 20)
account.deposit(50)
account.withdraw(30)
print(account.get_balance())