class BankAccount:
    def __init__(self,balance=0):
        self.balance=balance
    def deposit(self,amt):
        self.balance+=amt
        print(f"Deposited {amt}. Current balance: {self.balance}")
    def withdraw(self,amt):
        if amt<=self.balance:
            self.balance-=amt
            print(f"Withdrew {amt}. Remaining balance:{self.balance}")
        else:
            print("Insufficient balance!!")
    def checkbalance(self):
        print(f"Your current balance is {self.balance:.3f}")

class SavingsAccount(BankAccount):
    def addinterest(self):
        interest=self.balance*0.05
        self.balance+=interest
        print(f"Interest {interest:.2f} added.\nNew balance:{self.balance:.2f}")

class CurrentAccount(BankAccount):
    def withdraw(self,amt):
        fee=50
        if amt+fee<=self.balance:
            self.balance-=(amt+fee)
            print(f"Withdrew {amt} with {fee} servicefee. Remaining balance:{self.balance}")
        else:
            print("Not enough balance!")

s=SavingsAccount(10000)
s.addinterest()
s.checkbalance()
c=CurrentAccount(14000)
c.withdraw(1500)
c.checkbalance()
