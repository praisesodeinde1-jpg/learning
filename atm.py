class Machine:
    def __init__(self,balance = 0.0):
        self.balance = balance

    def display_balance(self):
            print(f"Your current balance is NGN{self.balance}")

    def deposit(self,amount):
                self.balance+=amount
                print(f"You have just deposited NGN{amount}")
                self.display_balance()
   
    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficent funds, please fund your account and try again")
        else:
            self.balance -=amount
            self.display_balance
