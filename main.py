class bank_account:
    bank_name = "Kenya Commercial Bank"
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"thanks for depositing Ksh {amount} your  bank balance is Ksh{self.balance}. Thankyou for trusting {self.bank_name}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("insufficient funds")
        else:
            self.balance -= amount
            print(f"you have withdrawn Ksh {amount} your bank balance is Ksh{self.balance}. Thankyou for trusting {self.bank_name}")

account1 = bank_account("john", 1000)
account1.deposit(500)

account1.withdraw(200)
