import math
import random
from BankAcct import BankAccount

class savings_Acct(BankAccount):

    # constructor method
    def __init__(self, customer_name, current_balance, minimum_balance, interest_rate):
        super().__init__(customer_name, current_balance, minimum_balance)
        self.interest_rate = interest_rate
        self.year = 0
        self.routing_num = random.randint(20, 40)

    # years method
    def addYears(self, years):
        self.year += years

    # Interest Calculation method
    def calculateInterest(self):
        self.current_balance = round(self.current_balance*(math.pow((1 + self.interest_rate), self.year)), 2)

    # info method
    def print_customer_information(self):
        print("\nName: ", self.customer_name, "\nCurrent Balance: ", self.current_balance,
              "\nSavings Account account number: ", self.account_num, "\nSavings Account Routing Number: ", self.routing_num,
              "\nInterest rate: ", self.interest_rate, "\nYears: ", self.year, " year(s)")