class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initial_amt, acc_name):
        self.balance = initial_amt
        self.name = acc_name
        print(f"\nAccount for '{self.name}' has created..\nBalance ={self.balance:.2f}")
        
    def get_balance(self):
        print(f"\nACCOUNT :'{self.name}' Balance :{self.balance:.2f}")  
    
    def deposit(self, amt):
        self.balance = self.balance + amt
        print("\nAmount Deposited...") 
        self.get_balance()
    
    def viable_transaction(self, amt):
        if self.balance >= amt:
            return
        else:
            raise BalanceException(f"SORRY ACCOUNT {self.name} HAS A BALANCE OF {self.balance:.2f}")

    def withdraw(self, amt):
        try:
            self.viable_transaction(amt)
            self.balance = self.balance - amt
            print("\nTRANSACTION COMPLETE....")
            self.get_balance()
        except BalanceException as error:
            print(f'TRANSACTION INTERRUPTED :{error}')

    def transfer(self, amt, acc):
        try:
            print("\nTRANSFER BEGINNING...")
            self.viable_transaction(amt)
            self.withdraw(amt)
            acc.deposit(amt)
            print("\nTRANSFER COMPLETED....")
            self.get_balance()
        
        except BalanceException as error:
            print(f'TRANSFER INTERRUPTED....{error}')