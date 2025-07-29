from bank_acc import *

karan = BankAccount(50000,"KARAN")
mohan = BankAccount(70000, "MOHAN")     

karan.get_balance()
mohan.get_balance()

karan.deposit(500)
mohan.deposit(1000)

karan.withdraw(10000)
mohan.withdraw(1500)

karan.transfer(500, mohan)