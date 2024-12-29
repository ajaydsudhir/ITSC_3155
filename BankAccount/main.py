from BankAcct import BankAccount
from savings_Acct import savings_Acct
from checking_Acct import checking_Acct

# scenario starts
# Instance 1 (Bank Account)
Customer_1 = BankAccount("John", 3000, 500)
Customer_1.deposit(500)
Customer_1.withdrawal(3500)
Customer_1.print_customer_information()
print()
# Instance 2 (Bank Account)
customer_2 = BankAccount("Doe", 4000, 1000)
customer_2.deposit(1000)
customer_2.withdrawal(500)
customer_2.print_customer_information()
print()
print()
Customer_1.transfer(customer_2, 100)
Customer_1.print_customer_information()
print()
customer_2.print_customer_information()
print()
print()
# scenario ends

# Instance 3 (Saving Account)
customer_3 = savings_Acct("Jane", 1000, 400, .05)
customer_3.print_customer_information()
customer_3.addYears(5)
customer_3.calculateInterest()
customer_3.print_customer_information()
print()



