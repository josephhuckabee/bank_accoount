    # first_name = str
    # last_name=  str
    # account_id = int
    # account_type  =str 
    # pin = int
    # balance= float

# .deposit(): Add money into the account and return the new balance.
# .withdraw(): Take money out by subtracting from balance and returning the withdrawn amount.
# .display_balance(): Print the current value of balance.

class bank_account:
    def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
        self.first_name = first_name
        self.last_name = last_name
        self.account_id = account_id
        self.account_type = account_type
        self.pin = pin
        self.balance = balance
        
    def display_balance(self):
        print(self.balance)
        
    def deposit(self, amount):
        self.balance += amount
        print(self.balance)
        return self.balance
    
    def withdraw(self, amount):
        self.balance -= amount
        print(self.balance)
        return self.balance

nial = bank_account("Niall", "Horan", 1234, "checking", 2385, 937050.89)
liam = bank_account("Liam", "Payne", 1235, "checking", 8406, 129000.09)
zayne = bank_account("Zayne", "Malik", 1236, "checking", 1053, 987050.89)
harry = bank_account("Harry", "Styles", 1237, "checking", 6915, 2126430.34)
louis = bank_account("Louis", "Thomlinson", 1238, "checking", 9429, 293850.89)

nial.deposit(999000)
liam.withdraw(500)
zayne.display_balance()