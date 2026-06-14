# Define Account Class and initialize its attributes
class Account:
    def __init__(self, account_number, account_balance, account_holder):
        self.account_number = account_number
        self.account_balance = account_balance
        self.account_holder = account_holder
        print("Account created successfully.")

    # Deposit money into the account
    def deposit(self, amount):
        self.account_balance += amount
        print("Deposit successful.")

    # Withdraw money from the account
    def withdraw(self, amount):
     if self.account_balance >= amount:
        self.account_balance -= amount
        print ("Withdrawal successful.")
     else:
        print ("Insufficient funds.")

    # Return current account balance
    def check_balance(self):
      return self.account_balance
