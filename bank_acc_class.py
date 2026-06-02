class BankAccount:

    def __init__(self , name , balance = 0):
        self.name = name
        self.balance = balance

    def deposit ( self , amount ):
        self.balance += amount
        print(f"succesfully deposited rs {amount}")

    def withdraw ( self , amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Successfully withdrew ₹{amount}")
        else:
            raise ValueError("Insufficient funds for this withdrawal!")
        
    def __str__(self):
        return f"Account Holder: {self.name} | Current Balance: ₹{self.balance}"
    
acc = BankAccount("Suraj", 1000)
print(acc)
acc.withdraw(500)
print(acc)

