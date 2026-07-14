class Customer:
    def __init__(self,customer_id,name,age,phone,email,address):
        self.customer_id = customer_id
        self.name        = name
        self.age         = age
        self.phone       = phone
        self.email       = email
        self.address     = address
    def display_info(self):
        print("\n------Customer Details------")
        print("CUSTOMER ID :", self.customer_id)
        print("NAME        :", self.name)
        print("AGE         :", self.age)
        print("PHONE       :",self.phone)
        print("EMAIL       :",self.email)
        print("ADDRESS     :",self.address)
    def update_info(self,new_customer_id,new_name,new_age,new_phone,new_email,new_address):
        self.customer_id = new_customer_id
        self.name        = new_name
        self.age         = new_age
        self.phone       = new_phone
        self.email       = new_email
        self.address     = new_address
class Account:
    def __init__(self,account_no,customer,balance,account_type):
        self.account_no     = account_no
        self.customer       = customer
        self.balance        = balance
        self.account_type   = account_type
    def deposite(self,amount):
        self.balance += amount
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successfully")
        else:
            print("Insufficient balance!")
    def check_balance(self):
        print(f"Current Balance: Rs {self.balance}")
class Bank:
    def __init__(self,bank_name):
        self.bank_name = bank_name
        self.accounts = []
    def create_account(self,account):
        self.accounts.append(account)
        print("Account created successfully")
    def display_all_account(self):
        for account in self.accounts:
            print("\n------ Account Details ------")
            print("Account No :", account.account_no)
            print("Customer   :", account.customer.name)
            print("Balance    :", account.balance)
            print("Type       :", account.account_type)
