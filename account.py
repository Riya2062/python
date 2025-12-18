class Account:
    def __init__(self,balance,acc_no):
        self.balance=balance
        self.acc_no=acc_no

    def debit(self,amount):
        if amount>self.balance:
            print("Insufficient Balance") 
        else:
            balance_after=self.balance-amount
            print("Balance left:",balance_after)
            self.balance=balance_after

    def credit(self,amount):
        balance_after=self.balance+amount
        print("Balance after credit:",balance_after)
        self.balance=balance_after

a1=Account(50000,"SB1001")
a1.debit(15000)
a1.credit(5000)

    