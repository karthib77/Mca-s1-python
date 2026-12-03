
class Bank:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount deposited successfully")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:", self.acc_no)
        print("Name:", self.name)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)


acc_no = int(input("Enter account number: "))
name = input("Enter account holder name: ")
acc_type = input("Enter account type: ")
balance = float(input("Enter initial balance: "))

b1 = Bank(acc_no, name, acc_type, balance)

deposit_amount = float(input("Enter amount to deposit: "))
b1.deposit(deposit_amount)

withdraw_amount = float(input("Enter amount to withdraw: "))
b1.withdraw(withdraw_amount)

b1.display()
